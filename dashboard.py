from pathlib import Path
import sys
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/"SourceCode"))
from run_analysis import run_analysis
st.set_page_config(page_title="E-commerce Conversion Funnel",page_icon="🛒",layout="wide")
st.title("E-commerce Conversion Funnel Analysis")
st.caption("Syntecxhub Data Analysis Internship – Task 3 | Synthetic demonstration data")
df,funnel,source,device,overall=run_analysis()
st.sidebar.header("Filters")
sources=st.sidebar.multiselect("Traffic source",sorted(df.Traffic_Source.unique()),default=sorted(df.Traffic_Source.unique()))
devices=st.sidebar.multiselect("Device",sorted(df.Device.unique()),default=sorted(df.Device.unique()))
filtered=df[df.Traffic_Source.isin(sources)&df.Device.isin(devices)].copy()
vis=int(filtered.Visit.sum()); views=int(filtered.Product_View.sum()); carts=int(filtered.Add_To_Cart.sum()); buys=int(filtered.Purchase.sum())
conv=buys/vis*100 if vis else 0
c1,c2,c3,c4=st.columns(4)
c1.metric("Sessions",f"{vis:,}");c2.metric("Product views",f"{views:,}");c3.metric("Purchases",f"{buys:,}");c4.metric("Visit-to-purchase",f"{conv:.2f}%")
st.subheader("Funnel stages")
fc=pd.DataFrame({"Stage":["Visit","Product View","Add to Cart","Purchase"],"Sessions":[vis,views,carts,buys]})
fig,ax=plt.subplots(figsize=(9,4));bars=ax.barh(fc.Stage,fc.Sessions);ax.invert_yaxis();ax.set_xlabel("Sessions");ax.set_title("Conversion Funnel")
for b,v in zip(bars,fc.Sessions):ax.text(v+max(vis,1)*.01,b.get_y()+b.get_height()/2,f"{v:,}",va="center")
ax.set_xlim(0,max(vis,1)*1.18);fig.tight_layout();st.pyplot(fig);plt.close(fig)
st.subheader("Conversion and drop-off")
rows=[]; vals=[vis,views,carts,buys]; names=["Visit","Product View","Add to Cart","Purchase"]
for i,name in enumerate(names):
    prev=vals[i-1] if i else vals[0]
    rows.append({"Stage":name,"Sessions":vals[i],"Conversion from previous stage (%)":100 if i==0 and vals[i] else (vals[i]/prev*100 if prev else 0),"Drop-off from previous stage (%)":0 if i==0 else ((prev-vals[i])/prev*100 if prev else 0)})
st.dataframe(pd.DataFrame(rows).round(2),width="stretch",hide_index=True)
left,right=st.columns(2)
with left:
    st.subheader("Purchase conversion by traffic source")
    sg=filtered.groupby("Traffic_Source").agg(Sessions=("Session_ID","nunique"),Purchases=("Purchase","sum"),Revenue=("Revenue_USD","sum")).reset_index()
    sg["Conversion (%)"]=sg.Purchases/sg.Sessions*100
    st.bar_chart(sg.set_index("Traffic_Source")[["Conversion (%)"]])
with right:
    st.subheader("Purchase conversion by device")
    dg=filtered.groupby("Device").agg(Sessions=("Session_ID","nunique"),Purchases=("Purchase","sum")).reset_index()
    dg["Conversion (%)"]=dg.Purchases/dg.Sessions*100
    st.bar_chart(dg.set_index("Device")[["Conversion (%)"]])
st.subheader("Session-level records")
search=st.text_input("Search session ID or user ID")
if search: filtered=filtered[filtered.Session_ID.str.contains(search,case=False)|filtered.User_ID.str.contains(search,case=False)]
st.dataframe(filtered,width="stretch",hide_index=True)
st.download_button("Download filtered session data",filtered.to_csv(index=False).encode("utf-8"),"filtered_funnel_sessions.csv","text/csv")
st.caption("All records are synthetic demonstration data and do not represent actual Syntecxhub or e-commerce customer activity.")
