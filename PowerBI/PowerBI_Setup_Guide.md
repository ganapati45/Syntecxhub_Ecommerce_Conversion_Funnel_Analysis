# Power BI setup guide

1. Open Power BI Desktop.
2. Select Get Data → Text/CSV and import `Output/funnel_summary.csv`.
3. Import `Output/traffic_source_performance.csv` and `Output/device_performance.csv`.
4. Create funnel or horizontal bar chart using Stage and Sessions.
5. Create bar charts for Traffic_Source vs Purchase_Conversion_Pct and Device vs Purchase_Conversion_Pct.
6. Add cards for Visits, Purchases, overall conversion and Revenue using session_analysis.csv.
7. Add slicers for Traffic_Source and Device.

Suggested measures (table name `session_analysis`):
```dax
Sessions = DISTINCTCOUNT(session_analysis[Session_ID])
Purchases = SUM(session_analysis[Purchase])
Revenue = SUM(session_analysis[Revenue_USD])
Conversion Rate = DIVIDE([Purchases], [Sessions], 0)
```
Format Conversion Rate as Percentage. The provided Streamlit dashboard is the ready-to-run interactive dashboard; this guide supports a native PBIX build in Power BI Desktop.
