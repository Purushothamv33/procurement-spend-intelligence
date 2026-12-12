CREATE TABLE purchase_orders(po_id TEXT PRIMARY KEY,supplier_id TEXT NOT NULL,category TEXT NOT NULL,po_date TEXT NOT NULL,promised_date TEXT NOT NULL,received_date TEXT NOT NULL,ordered_qty INTEGER NOT NULL CHECK(ordered_qty>0),received_qty INTEGER NOT NULL CHECK(received_qty>=0),unit_price REAL NOT NULL CHECK(unit_price>=0),po_value REAL NOT NULL CHECK(po_value>=0),cost_center TEXT NOT NULL);
CREATE INDEX idx_po_supplier ON purchase_orders(supplier_id);
CREATE INDEX idx_po_category ON purchase_orders(category);
