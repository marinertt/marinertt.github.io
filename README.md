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
| `/dc-transit/` | Public Transport + Parking research tabs |
| `/dc-transit/transit/map.html` | Full-screen Public Transport map |
| `/dc-transit/parking/` | Neighborhood parking curb length |
| `/dc-transit/map.html` | Compatibility redirect to the transit map |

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
- [Calculation notebooks](https://github.com/marinertt/dc-parking-project/tree/main/transit/notebooks).
- Public aggregate model data: compressed snapshot; browser decompression.
- No API keys or backend needed by visitors.
- Source/terms: `dc-transit/transit/DATA-SOURCES.md`.
- Snapshot metadata: `dc-transit/transit/snapshot.json`.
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

## Parking tab

- URL: `/dc-transit/#parking`; Public Transport remains the default.
- App + immutable releases: `dc-transit/parking/`.
- Research source: `dc-parking-project/parking/`; app source in `parking/web/`.
- Current map: curb length only, in a transit-style sidebar / full-height-map layout.
- Current derived release: `20261210-curb-length`; parent source audit: `20261210-source-audit`.
- Publish from the research repository:

```sh
python3 parking/src/lengths.py parking/data/20261210-source-audit parking/data/20261210-curb-length
python3 parking/src/export_site.py parking/data/20261210-curb-length --site-root /path/to/marinertt.github.io
```

- Index points to one matching snapshot; payload hash checked in the browser.
- No visitor API calls, API keys, or paid map service.
- Full selected source records and metadata: versioned ZIP; retain DDOT/Census source attribution.
- Older `/dc-transit/data.json.gz` and metadata URLs remain compatibility copies.

## Parking browser checks

```sh
npm install --no-save playwright
npx playwright install chromium
SITE_BASE_URL=http://127.0.0.1:8001 node tests/parking.browser.cjs
```

- Optional `CHROME_BIN`: installed Chrome executable.
- Optional `ARTIFACT_DIR`: screenshot folder.
- Checks source totals, Southwest selection, missing counts, history/keyboard tabs, transit controls, mobile overflow.
- Public tile requests blocked during automated checks.

## The Other Half

- `/the-other-half/`: synthetic hiring experiment, hidden-outcome reveal, policy and metric definitions, work-standard outcome, exports and versioned scenario links.
- `/the-other-half/#assumption-tracker`: sourced evidence and limitations on the selective-labels premise; employer prevalence remains unestablished.

Built from `marinertt/the-other-half` with `npm run build:site`. Copy that project's `dist/` into `the-other-half/` here. Preserve the subdirectory asset base and the homepage and portfolio navigation links. No backend or real applicant data.

The experiment's `#who-gets-missed` section covers eight research examples: autistic candidates and question design, observed-task pressure, accents, disability disclosure, motherhood signals, racialized names, age cues, and cultural matching. A featured autism video/transcript comparison and newer alternative-assessment studies show why the evidence format matters. Each example identifies outcomes, favored comparisons, limitations and primary sources. Research filters and selected-policy context do not assign demographic identities or penalties to simulated people.
