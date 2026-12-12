from pathlib import Path
import sqlite3,pandas as pd
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/"outputs"; MULTIPLE=1.35
def run():
 OUT.mkdir(exist_ok=True); d=pd.read_csv(ROOT/"data/purchase_orders.csv")
 if d.po_id.isna().any() or not d.po_id.is_unique: raise ValueError("PO IDs must be unique")
 for c in ["po_date","promised_date","received_date"]: d[c]=pd.to_datetime(d[c],errors="coerce")
 for c in ["ordered_qty","received_qty","unit_price","po_value"]: d[c]=pd.to_numeric(d[c],errors="coerce")
 if d.isna().any().any() or (d.ordered_qty<=0).any() or (d.received_qty<0).any() or (d.received_qty>d.ordered_qty).any(): raise ValueError("Invalid PO data")
 d["calculated_value"]=(d.ordered_qty*d.unit_price).round(2); d["value_variance"]=(d.po_value-d.calculated_value).round(2)
 d["days_late"]=(d.received_date-d.promised_date).dt.days.clip(lower=0); d["on_time"]=d.received_date<=d.promised_date
 d["fill_rate"]=d.received_qty/d.ordered_qty; med=d.groupby("category").unit_price.transform("median")
 d["price_review_flag"]=d.unit_price>med*MULTIPLE; d["short_receipt_flag"]=d.received_qty<d.ordered_qty; d["late_flag"]=~d.on_time
 flags=[("Price above category screen","price_review_flag"),("Short receipt","short_receipt_flag"),("Late delivery","late_flag"),("PO value mismatch","value_variance")]
 d["review_reason"]=d.apply(lambda x:"; ".join([label for label,col in flags if (abs(x[col])>.02 if col=="value_variance" else bool(x[col]))]) or "No rule-based exception",axis=1)
 s=d.groupby("supplier_id",as_index=False).agg(po_count=("po_id","count"),total_spend=("po_value","sum"),on_time_rate=("on_time","mean"),fill_rate=("fill_rate","mean"),late_orders=("late_flag","sum"),short_receipts=("short_receipt_flag","sum"),price_review_count=("price_review_flag","sum"))
 s["on_time_rate"]=(s.on_time_rate*100).round(1); s["fill_rate"]=(s.fill_rate*100).round(1)
 c=d.groupby("category",as_index=False).agg(po_count=("po_id","count"),total_spend=("po_value","sum"),avg_unit_price=("unit_price","mean"))
 e=d[d.review_reason!="No rule-based exception"].copy().sort_values(["days_late","po_value"],ascending=False)
 for name,obj in [("po_analysis",d),("supplier_scorecard",s),("category_spend",c),("exception_queue",e)]: obj.to_csv(OUT/f"{name}.csv",index=False)
 with pd.ExcelWriter(OUT/"procurement_review.xlsx",engine="xlsxwriter") as w:
  d.to_excel(w,sheet_name="PO Analysis",index=False); s.to_excel(w,sheet_name="Supplier Scorecard",index=False); c.to_excel(w,sheet_name="Category Spend",index=False); e.to_excel(w,sheet_name="Exception Queue",index=False)
 with sqlite3.connect(OUT/"procurement.sqlite") as con:
  d.to_sql("po_analysis",con,if_exists="replace",index=False); s.to_sql("supplier_scorecard",con,if_exists="replace",index=False)
 return {"purchase_orders":len(d),"suppliers":d.supplier_id.nunique(),"spend":round(float(d.po_value.sum()),2),"exceptions":len(e),"on_time_pct":round(float(d.on_time.mean()*100),1)}
if __name__=="__main__": print(run())
