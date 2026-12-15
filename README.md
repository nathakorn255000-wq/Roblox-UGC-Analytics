# Roblox UGC Business Analytics
**TCAS70 portfolio | Thammasat University (Rangsit) | Data Science and Innovation**

A descriptive analytics case study using four real Roblox Creator Analytics screenshots submitted by the business operator. AI assisted the implementation and documentation; the applicant should learn, run, verify and explain the code.

## Run locally
Install standard Python 3.11 or 3.12 from python.org. From this project folder in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open the URL printed by Streamlit (usually http://localhost:8501). Use the sidebar to navigate five pages. The product page permits selection, sorting and CSV export. The Plotly choropleth may require an internet connection to fetch geographic geometry; the country bar chart remains useful offline.

To regenerate English print-ready PNG exports:
```powershell
.\.venv\Scripts\python.exe export_charts.py
```
The portfolio A4 PNG/PDF is included separately; the Windows PowerShell renderer is `export_portfolio.ps1`.

## Architecture
| File | Role |
|---|---|
| data/*.csv | Manually verified source values, not estimated time series |
| data_loader.py | Load, type-check, check completeness and reconcile aggregates |
| analysis.py | Derive shares, averages, rankings, residuals and concentrations |
| charts.py | Plotly charts for browser interaction |
| app.py | Streamlit UI and Pandas filtering |
| export_charts.py | Reproducible Matplotlib charts |
| export_portfolio.ps1 | A4 Thai/English print layout |
| tests/test_analysis.py | Automated validation / formula tests |
| DATA_SOURCES.md, DATA_LIMITATIONS.md | Evidence and uncertainty |
| INTERVIEW_GUIDE_TH.md | Study guide, 30 Q&As and exercises |

## Results
Revenue 121,479 Robux; 6,874 sales; 48 listed rows, only ten visible. Visible rows total 99,872 Robux and 5,642 units. The aggregate residual is 21,607 Robux and 1,232 units (38 unseen products; no invented individual rows). Miku contributes 46.83% of reported revenue and the top three visible items contribute 59.89%. The overall weighted average revenue per unit sold is 17.67 Robux, not profit. The ten displayed countries account for 73.3% of Miku's reported country breakdown; other countries are approximately 26.7% (rounded source values; denominator unspecified).

## Reproducibility and QA status
Core unit tests ran using an existing embedded Python 3.8 with NumPy; Matplotlib exports use that runtime. Standard Python was not installed on PATH and dependency installation from the package index could not complete in this restricted environment. Streamlit/Pandas/Plotly runtime launch and browser interaction therefore require local installation and verification. The app is provided as source; the dashboard PNG is a designed static overview, not a screenshot of a running Streamlit instance. Original Library image materialization failed; private source links are in assets/original_screenshots/README.md.

## GitHub and privacy
Source code is modular and ready for Git. Before making a public repository, confirm permission to disclose revenue and item details; redact private identifiers in source screenshots, and do not commit authentication credentials. No passwords, tokens, buyer identities, API keys or machine learning predictions are required.


## Offline review companion
Open `offline_preview.html` directly in your local browser (no Python required). It contains static print charts plus a search/sort/CSV product table and section navigation. It is an alternative preview, not Streamlit, and does not include the choropleth. The build script is `export_offline.py`; run after generating PNGs. Browser file access was blocked during QA, so review it on your own computer.

To regenerate the A4 portfolio, run `./export_portfolio.ps1` in Windows PowerShell and then `python export_pdf.py` using the installed project Python. Read `QA_REPORT.md` for completed and pending checks.
