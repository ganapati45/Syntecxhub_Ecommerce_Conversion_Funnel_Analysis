from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "Dataset" / "ecommerce_sessions_synthetic.csv"
OUT = ROOT / "Output"
CHARTS = ROOT / "Visualizations"
OUT.mkdir(exist_ok=True); CHARTS.mkdir(exist_ok=True)

def run_analysis():
    df = pd.read_csv(DATA, parse_dates=["Session_Date"])
    required = ["Session_ID", "Traffic_Source", "Device", "Visit", "Product_View", "Add_To_Cart", "Purchase", "Revenue_USD"]
    missing = [c for c in required if c not in df.columns]
    if missing: raise ValueError(f"Missing required columns: {missing}")
    df = df.drop_duplicates(subset=["Session_ID"]).copy()
    df[required[3:7]] = df[required[3:7]].fillna(0).astype(int)
    df["Revenue_USD"] = pd.to_numeric(df["Revenue_USD"], errors="coerce").fillna(0)
    # Ensure funnel stages are logically ordered.
    df["Product_View"] = df["Product_View"].clip(0,1) * df["Visit"]
    df["Add_To_Cart"] = df["Add_To_Cart"].clip(0,1) * df["Product_View"]
    df["Purchase"] = df["Purchase"].clip(0,1) * df["Add_To_Cart"]
    stages = ["Visit", "Product_View", "Add_To_Cart", "Purchase"]
    labels = ["Visit", "Product View", "Add to Cart", "Purchase"]
    counts = [int(df[s].sum()) for s in stages]
    rates = [100.0] + [counts[i]/counts[i-1]*100 if counts[i-1] else 0 for i in range(1,len(counts))]
    overall = counts[-1]/counts[0]*100 if counts[0] else 0
    drop = [0.0] + [(counts[i-1]-counts[i])/counts[i-1]*100 if counts[i-1] else 0 for i in range(1,len(counts))]
    funnel = pd.DataFrame({"Stage":labels,"Sessions":counts,"Conversion_From_Previous_Pct":np.round(rates,2),"Drop_Off_From_Previous_Pct":np.round(drop,2)})
    funnel.to_csv(OUT/"funnel_summary.csv",index=False)
    by_source = df.groupby("Traffic_Source",dropna=False).agg(Sessions=("Session_ID","nunique"),Product_Views=("Product_View","sum"),Add_To_Cart=("Add_To_Cart","sum"),Purchases=("Purchase","sum"),Revenue_USD=("Revenue_USD","sum")).reset_index()
    by_source["Purchase_Conversion_Pct"] = (by_source.Purchases/by_source.Sessions*100).round(2)
    by_source.to_csv(OUT/"traffic_source_performance.csv",index=False)
    by_device = df.groupby("Device").agg(Sessions=("Session_ID","nunique"),Purchases=("Purchase","sum"),Revenue_USD=("Revenue_USD","sum")).reset_index()
    by_device["Purchase_Conversion_Pct"]=(by_device.Purchases/by_device.Sessions*100).round(2)
    by_device.to_csv(OUT/"device_performance.csv",index=False)
    daily = df.groupby(df.Session_Date.dt.date).agg(Sessions=("Session_ID","nunique"),Purchases=("Purchase","sum"),Revenue_USD=("Revenue_USD","sum")).reset_index().rename(columns={"Session_Date":"Date"})
    daily.to_csv(OUT/"daily_performance.csv",index=False)
    df.to_csv(OUT/"session_analysis.csv",index=False)
    # Funnel chart
    fig,ax=plt.subplots(figsize=(9,5)); bars=ax.barh(labels,counts); ax.invert_yaxis(); ax.set_xlabel("Number of sessions"); ax.set_title("E-commerce Conversion Funnel")
    for b,v in zip(bars,counts): ax.text(v+max(counts)*.01,b.get_y()+b.get_height()/2,f"{v:,}",va="center")
    ax.set_xlim(0,max(counts)*1.18); fig.tight_layout(); fig.savefig(CHARTS/"conversion_funnel.png",dpi=160); plt.close(fig)
    # traffic source chart
    fig,ax=plt.subplots(figsize=(9,5)); tmp=by_source.sort_values("Purchase_Conversion_Pct",ascending=True); ax.barh(tmp.Traffic_Source,tmp.Purchase_Conversion_Pct); ax.set_xlabel("Purchase conversion rate (%)"); ax.set_title("Purchase Conversion by Traffic Source"); fig.tight_layout(); fig.savefig(CHARTS/"conversion_by_source.png",dpi=160); plt.close(fig)
    # device chart
    fig,ax=plt.subplots(figsize=(7,4)); ax.bar(by_device.Device,by_device.Purchase_Conversion_Pct); ax.set_ylabel("Purchase conversion rate (%)"); ax.set_title("Purchase Conversion by Device"); fig.tight_layout(); fig.savefig(CHARTS/"conversion_by_device.png",dpi=160); plt.close(fig)
    # Daily trend
    fig,ax=plt.subplots(figsize=(10,4)); ax.plot(pd.to_datetime(daily.iloc[:,0]),daily.Purchases); ax.set_ylabel("Purchases"); ax.set_title("Daily Purchases Trend"); fig.autofmt_xdate(); fig.tight_layout(); fig.savefig(CHARTS/"daily_purchases.png",dpi=160); plt.close(fig)
    summary = [f"Sessions: {counts[0]:,}",f"Product views: {counts[1]:,}",f"Add-to-cart: {counts[2]:,}",f"Purchases: {counts[3]:,}",f"Overall visit-to-purchase conversion: {overall:.2f}%",f"Total revenue: ${df.Revenue_USD.sum():,.2f}",f"Largest stage drop-off: {labels[1:][int(np.argmax(drop[1:]))]} ({max(drop[1:]):.2f}%)"]
    (OUT/"analysis_summary.txt").write_text("\n".join(summary)+"\n",encoding="utf-8")
    return df, funnel, by_source, by_device, overall

if __name__ == "__main__":
    df,funnel,source,device,overall=run_analysis()
    print("SUCCESS: funnel analysis completed")
    print("Sessions:",len(df),"Purchases:",int(df.Purchase.sum()),"Overall conversion:",round(overall,2),"%")
    print(funnel.to_string(index=False))
