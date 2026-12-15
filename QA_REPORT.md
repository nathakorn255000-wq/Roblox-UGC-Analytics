# QA report — 15 December 2026

- Visual source verification: all user-supplied numeric fields matched four images. Miku values cross-checked in three screenshots. Full Don Quixote title retained. Source image files could not be materialized locally; private links preserved.
- Python syntax: all project source files compiled successfully using the existing embedded Python 3.8.8 interpreter.
- Automated analytics tests: 7 passed. Tested source totals, residual reconciliation, weighted average, country sums, rank, full-total donut and invalid numeric data.
- Streamlit integration test: 1 skipped because Streamlit/Pandas/Plotly are unavailable. Standard dependency installation attempted using Python 3.13 pip and failed because no package distributions were available under network restrictions. No claim of full live app validation.
- Exports: 9 English chart/summary PNGs, 300 DPI, 3600x2100 (dashboard 4200x2400). A4 Thai/English PNG 2480x3508 at 300 DPI, and one-page PDF (595.2x841.92 pt). Portfolio image and PDF embedded JPEG inspected visually; text and charts legible. PDF is print-ready raster, not editable vector or searchable text.
- Offline HTML companion produced with in-file images and responsive layout; local browser file access was blocked. Source-level JavaScript tests can verify filtering and navigation, but visual/interactive browser QA remains to be done by the user.
- No private credentials or fabricated buyer/product/time-series data included.
Offline companion JS source-level check passed: 10 rows, search, growth sort and navigation with a minimal DOM stub (not browser QA).
