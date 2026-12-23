#!/usr/bin/env python3
"""Currency Finder — flat world map, tap a country, see its currency vs USD.
Rates: open.er-api.com free tier (no key), cached on disk, honest timestamps."""
import json, os, time, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = int(os.environ.get("PORT", "8136"))
VERSION = open(os.path.join(ROOT, "VERSION")).read().strip() if os.path.exists(os.path.join(ROOT, "VERSION")) else "1.0.0"
CACHE = os.path.join(ROOT, "data", "rates-cache.json")
MAX_AGE = 6 * 3600

def fetch_rates():
    req = urllib.request.Request("https://open.er-api.com/v6/latest/USD",
                                 headers={"User-Agent": "CurrencyFinder/1.0 (personal)"})
    with urllib.request.urlopen(req, timeout=15) as r:
        d = json.load(r)
    out = {"rates": d["rates"], "updated_utc": d.get("time_last_update_utc", ""),
           "next_utc": d.get("time_next_update_utc", ""), "fetched_at": int(time.time()),
           "source": "open.er-api.com (free)"}
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    with open(CACHE, "w") as f: json.dump(out, f)
    return out

def get_rates():
    cached = None
    if os.path.exists(CACHE):
        try: cached = json.load(open(CACHE))
        except Exception: cached = None
    if cached and time.time() - cached.get("fetched_at", 0) < MAX_AGE:
        cached["stale"] = False; return cached
    try:
        fresh = fetch_rates(); fresh["stale"] = False; return fresh
    except Exception as e:
        if cached:
            cached["stale"] = True; cached["error"] = str(e); return cached
        return {"rates": {"USD": 1}, "updated_utc": "", "fetched_at": 0, "stale": True,
                "source": "open.er-api.com (free)", "error": str(e)}

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def send_bytes(self, body, ctype, code=200, extra=None):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-cache")
        for k, v in (extra or {}).items(): self.send_header(k, v)
        self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        p = self.path.split("?")[0]
        if p in ("/", "/index.html"):
            self.send_bytes(open(os.path.join(ROOT, "index.html"), "rb").read(), "text/html; charset=utf-8")
        elif p == "/healthz":
            self.send_bytes(json.dumps({"ok": True, "version": VERSION, "service": "currency-finder"}).encode(), "application/json")
        elif p == "/api/rates":
            self.send_bytes(json.dumps(get_rates()).encode(), "application/json")
        elif p == "/data/countries.json.gz":
            self.send_bytes(open(os.path.join(ROOT, "data/countries.json.gz"), "rb").read(),
                            "application/json", extra={"Content-Encoding": "gzip"})
        else:
            self.send_bytes(b"not found", "text/plain", 404)

if __name__ == "__main__":
    print(f"Currency Finder v{VERSION} on :{PORT}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
