
# Procurement Spend Intelligence

Procurement analytics for spend visibility, supplier performance and purchase-order exception triage.

## Features
- Spend by supplier, category and cost centre
- Supplier scorecards: on-time delivery, fill rate, spend and exception counts
- Rule-based late delivery, short receipt, price-screen and PO-value mismatch flags
- Excel management workbook, CSV outputs and SQLite reporting tables
- Interactive Streamlit dashboard and downloadable exception queue

## Run
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python -m src.pipeline
streamlit run app.py
pytest -q
```
Dataset: 420 synthetic POs across 25 suppliers and five categories. No real company data.

## Methodology
On-time means receipt on or before promised date. Fill rate is received quantity / ordered quantity. A price review flag is triggered above 1.35x the category median. This is only a screening signal: compare specifications, contracts, freight, tax and currency before escalation. All flags require human review.

## Outputs
`outputs/po_analysis.csv`, `supplier_scorecard.csv`, `category_spend.csv`, `exception_queue.csv`, `procurement_review.xlsx`, `procurement.sqlite`.

## Portfolio description
Built a procurement analytics workflow with Python, pandas, SQL, Excel and Streamlit to analyse purchasing spend, benchmark supplier delivery and fulfilment, and prioritise orders requiring procurement review.
