from pathlib import Path
import pandas as pd,plotly.express as px,streamlit as st
O=Path(__file__).resolve().parent/"outputs"; st.set_page_config(page_title="Procurement Spend Intelligence",layout="wide")
st.title("Procurement Spend Intelligence"); st.caption("Spend visibility • supplier performance • exception triage")
p=O/"po_analysis.csv"
if not p.exists(): st.warning("Run python -m src.pipeline first."); st.stop()
d=pd.read_csv(p); a,b,c,e=st.columns(4); a.metric("Purchase orders",len(d)); b.metric("Total spend",f"${d.po_value.sum():,.0f}"); c.metric("On-time delivery",f"{d.on_time.astype(bool).mean()*100:.1f}%"); e.metric("Orders for review",(d.review_reason!="No rule-based exception").sum())
l,r=st.columns(2)
with l: st.plotly_chart(px.bar(d.groupby("category",as_index=False).po_value.sum(),x="category",y="po_value"),use_container_width=True)
with r:
 s=d.groupby("supplier_id",as_index=False).on_time.apply(lambda x:x.astype(bool).mean()*100); s.columns=["supplier_id","on_time_pct"]
 st.plotly_chart(px.bar(s.sort_values("on_time_pct"),x="supplier_id",y="on_time_pct"),use_container_width=True)
st.subheader("Exception worklist"); cats=st.multiselect("Categories",sorted(d.category.unique()),default=sorted(d.category.unique()))
q=d[d.category.isin(cats)&(d.review_reason!="No rule-based exception")]
st.dataframe(q,use_container_width=True,hide_index=True); st.download_button("Download exceptions",q.to_csv(index=False),"exception_queue.csv","text/csv")
st.info("Synthetic demonstration. Exception flags are screening signals requiring human review.")
