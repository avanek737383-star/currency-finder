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

Version: see VERSION (v1.2.0, Dec 25 2026: limb-arc hemisphere clipping so
back-face land (Russia over the pole) no longer shows through the globe,
great-circle densified borders, swipe spin 0.45x -> 0.60x finger arc so a
swipe carries the globe a bit farther, and a compact centered country sheet
— X top-left, country name + conversion on one shrinking line, conversion
input at the top of the card with input = converted on one line, coins &
notes chips centered, honest "not listed" when a currency has no curated
denominations; denominations cover 45 of 135 currencies, the majors).
v1.1.1, Dec 24 2026: centered zoom, header clear of hub pills, full-name
legend.
