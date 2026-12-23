# Currency Finder

Orthographic globe (no satellite imagery, spin with one finger, pinch to zoom): every country is shaded by what
one unit of its currency is worth against $1 USD — green worth more, red worth
less. Tap a country (or search country/currency) to see its currency name,
symbol, coins & notes denominations for major currencies, the conversion rate
both ways, how much more/less one unit is worth than a dollar, and a quick
converter.

- Rates: open.er-api.com free tier (no key), cached 6h on disk, honest
  updated/stale timestamp shown on the map. For exploring, not trading.
- Country shapes: johan/world.geo.json (public domain-ish Natural Earth).
- Currency metadata: mledoze/countries dataset, bundled in data/countries.json.gz.
- Runs on the NUC :8136, Tailscale Serve :8503, OpenRC persistent.

Version: see VERSION (v1.1.0, Dec 23 2026: globe projection replacing the
stretched flat map, damped 1-finger spin, hub loader ready-signal so the
percentage honestly reaches 100, search pill clear of hub Awake/X).
