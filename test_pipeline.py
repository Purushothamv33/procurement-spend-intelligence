import pandas as pd
def test_sample_keys_and_quantity_bounds():
 d=pd.read_csv("data/purchase_orders.csv")
 assert d.po_id.notna().all() and d.po_id.is_unique
 assert (d.ordered_qty>0).all() and (d.received_qty>=0).all() and (d.received_qty<=d.ordered_qty).all()
def test_po_value_math():
 d=pd.read_csv("data/purchase_orders.csv")
 assert ((d.ordered_qty*d.unit_price).round(2)-d.po_value).abs().max()<0.02
