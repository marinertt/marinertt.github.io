Prepared parking sign and curb data

All data files are direct static downloads. Gzip files contain CSV, JSON or GeoJSON.
Sign street_side is left/right relative to the native road route direction; not compass N/S/E/W.
Original numeric SIDE and decoded sign arrows are separate fields. Unknowns remain flagged.
Current sides resolve from exact matched native curb-zone references. The separate native
block-face attribute table uses a different key generation and is not forced into these joins.
Source sign ANC/ward tags are original attributes. Model section allocations use map boundaries.
Prepared source exports retain all records; only modeled sections have reviewed access masks applied.
No user what-if edits, occupancy or live parking permission are implied.

See manifest.json for release, counts, SHA-256 checksums, source fingerprints and format.
See schema.json for field meanings and limitations.
Original uploaded CSVs are preserved in original-sign-export.zip.
