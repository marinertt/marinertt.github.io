# SPARKTACUS · Todd Marino

Consulting portfolio: https://www.sparktacus.io/

## Pages

- `/`: consulting homepage and showcase navigation.
- `/storage-consulting/`: Storage & Cloud Cost Optimization service showcase.
- `/job-monitor/`: static MCP workbench simulation with synthetic job postings.
- `/storage-consulting/calculator/`: interactive storage and database cost lab,
  including English, German, and Arabic translations.

Static HTML, CSS, and JavaScript. No runtime backend, account, or analytics is
required. GitHub Pages publishes the root of `main`. `CNAME` preserves the custom
domain; `.nojekyll` serves these files directly.

## Preview and checks

From this repository:

```sh
python3 -m http.server 8001
node --test tests/calculator.test.cjs
python3 tests/check_site.py
```

Open http://localhost:8001/. Root-relative portfolio links require serving this
repository as the server root.

## Editing and adding showcases

Edit `index.html` for the homepage, `storage-consulting/index.html` for the service
page, and `assets/site.css` for shared portfolio styling. Add another showcase as
a folder with `index.html`; add its navigation link to each portfolio page and a
showcase entry on the homepage. Add a link to the project's source repository.

The calculator is a self-contained copy of the local `orders-storage-demo/docs/`
app, with portfolio return navigation added. Updates to that original demo need
to be copied here, preserving the portfolio links. Calculations are in `lab.js`
and `pricing.js`; translation JSON files live in `locales/`. i18next 25.6.3 and its
MIT license are bundled in `vendor/`. Language selection follows browser
preferences, with English fallback.

The Job Monitor page is generated from the private `job-board-mcp` project. To
refresh it, run `python scripts/build_pages.py --output /path/to/marinertt.github.io/job-monitor`
from that repository, then run this site's checks and publish this repository.
The hosted workbench is a simulation: Pages cannot run the Python MCP server, so
it does not search for or verify live jobs or write to a workbook.

## Estimate scope

Pricing is a saved USD snapshot checked November 19, 2026, linked to official
provider sources in the calculator. Object-storage volume is annual CSV input;
retention is 1–14 years, default 7, and costs assume a full retention window.
Source database inputs are separate. RDS uses an editable Single-AZ PostgreSQL
example; Atlas uses an editable starting quote, not automatic capacity pricing.
No free tiers, credits, or taxes are deducted. Unentered request, retrieval,
transfer, minimum-duration, backup, replica, and migration charges are excluded.
The sample format comparison is based on synthetic orders, not client outcomes.


## DC Transit Map

`/dc-transit/` is the map guide and embedded explorer; `/dc-transit/map.html` opens it full screen. Public aggregate model data are loaded from a gzip payload and decompressed in a modern browser. No API credentials or backend are required. Map tiles use the canonical OpenStreetMap endpoint with a strict-origin-when-cross-origin referrer policy; retain attribution. Do not preload or bulk download tiles.

To refresh from the local research project, run `python3 scripts/import_transit_map.py /path/to/dc-parking-project`, check the snapshot dates and map guide, then run the site and browser checks. This copies only the template, aggregated cached payload and Leaflet assets; private configuration and raw housing/address inputs are not published. The importer checks the public payload against private configuration values without printing them. Keep the guide's dates and methodology aligned with the imported snapshot.
