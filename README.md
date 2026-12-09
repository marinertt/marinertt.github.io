# SPARKTACUS · Todd Marino

- **[Live website](https://www.sparktacus.io/)**
- Static HTML / CSS / JavaScript; GitHub Pages from `main`.
- Custom domain: `www.sparktacus.io`; preserve `CNAME` and `.nojekyll`.
- No runtime backend, accounts, or analytics required.

## Pages

| Page | Purpose |
| --- | --- |
| `/` | Homepage and project showcases |
| `/about/` | Background and approach |
| `/storage-consulting/` | Storage / cloud optimization |
| `/storage-consulting/calculator/` | Interactive storage and database cost lab |
| `/job-monitor/` | Static MCP workbench simulation |
| `/dc-transit/` | Population / transit guide and interactive map |
| `/dc-transit/map.html` | Full-screen transit map |

## Preview and checks

```sh
python3 -m http.server 8001
python3 tests/check_site.py
node --test tests/calculator.test.cjs
```

- Preview: http://localhost:8001/.
- Serve repository root; navigation uses root-relative links.
- Browser checks: desktop/mobile layout, map loading, filters, and export.
- Automated map checks: intercept public tile requests; no bulk tile downloads.

## Edit the site

- Homepage: `index.html`.
- Shared styling: `assets/site.css`.
- New showcase: folder with `index.html`.
- Add its link to each page's navigation and the homepage.
- Link the project source and explain data / simulation limits.

## DC Transit Map

- [Research source](https://github.com/marinertt/dc-parking-project).
- [Calculation notebooks](https://github.com/marinertt/dc-parking-project/tree/main/notebooks).
- Public aggregate model data: compressed snapshot; browser decompression.
- No API keys or backend needed by visitors.
- Source/terms: `dc-transit/DATA-SOURCES.md`.
- Snapshot metadata: `dc-transit/snapshot.json`.
- Refresh:

```sh
python3 scripts/import_transit_map.py /path/to/dc-parking-project
```

- Keep guide dates aligned with imported scenarios.
- Publish aggregate payload and assets only.
- Exclude `.env`, raw housing/address data, and local environments.
- Canonical OSM tile endpoint; retain referrer policy and attribution.
- Retain ODbL obligations and bundled Leaflet BSD license.

## Storage lab

- Source copy: local `orders-storage-demo/docs/`.
- Update app files; preserve portfolio return navigation.
- Calculations: `lab.js`, `pricing.js`.
- Translations: `locales/`; English, German, Arabic.
- Bundled i18next 25.6.3 + MIT license.
- Pricing: USD snapshot, November 19, 2026.
- Volume: annual CSV input; retention 1–14 years, default 7.
- Database inputs: separate from file-storage volume.
- RDS: editable Single-AZ example; Atlas: editable starting quote.
- Unentered request/transfer/retrieval/backup/migration costs excluded.
- Format comparison: synthetic orders; not promised client savings.

## Job Monitor

- Source: private `job-board-mcp` project.
- Refresh: `python scripts/build_pages.py --output /path/to/marinertt.github.io/job-monitor`.
- Hosted version: simulation with synthetic postings.
- No live job search, verification, workbook writes, or applications.
