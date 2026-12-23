# Syntecxhub - E-commerce Conversion Funnel Analysis

**Data Analysis Internship | Task 3 | Project 1**

A Python and Streamlit project analyzing the e-commerce journey:

**Visit -> Product View -> Add to Cart -> Purchase**

> **Data disclosure:** The included dataset is synthetic demonstration data generated for this project. It is not actual Syntecxhub, retailer, or customer data. All calculated results are illustrative only.

## What the project does

- Cleans and validates session-level website activity.
- Counts sessions reaching each funnel stage.
- Calculates stage conversion and drop-off percentages.
- Compares purchase conversion by traffic source and device.
- Identifies the largest funnel drop-off.
- Provides an interactive Streamlit dashboard with filters, search, charts, and CSV download.

## Sample results (synthetic data)

- Sessions: **15,000**
- Product views: **11,070**
- Add-to-cart sessions: **3,854**
- Purchases: **1,580**
- Overall visit-to-purchase conversion: **10.53%**
- Largest stage drop-off: **65.19%** between Product View and Add to Cart
- Simulated revenue: **$134,014.57**

These are outputs from the included synthetic dataset, not real business performance.

## Run on Windows

1. Install Python 3.12.
2. Extract this ZIP file.
3. Double-click `START_PROJECT.bat`. It creates a virtual environment, installs packages, and runs the analysis.
4. Double-click `OPEN_DASHBOARD.bat` to start the dashboard.
5. Open `http://localhost:8501` in your browser.

## Run manually in PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python SourceCode\run_analysis.py
streamlit run dashboard.py
```

## Project structure

- `Dataset/` - synthetic session-level CSV data
- `SourceCode/` - Python analysis program
- `Output/` - funnel summary, traffic-source/device summaries, daily performance and session-level output
- `Visualizations/` - funnel, channel, device and daily charts
- `Documentation/` - project report, data dictionary, business insights and Power BI guide
- `PowerBI/` - optional Power BI setup guidance
- `dashboard.py` - interactive Streamlit dashboard

## Main deliverables

- `Documentation/Project_Report.pdf` - printable project report
- `Documentation/Project_Report.md` - editable Markdown report
- `Output/funnel_summary.csv` - funnel counts and rates
- `Output/traffic_source_performance.csv` - source comparison
- `Output/device_performance.csv` - device comparison
- `dashboard.py` - interactive dashboard

## Method and limitations

Each row represents one session. A session can reach a stage only if it reached the prior stage. Stage conversion is the current-stage count divided by the previous-stage count. Overall conversion is purchases divided by visits. This is session-level analysis, not person-level attribution across multiple sessions. Real-world use should validate event definitions, sessionization, consent, bot filtering, and attribution windows.
