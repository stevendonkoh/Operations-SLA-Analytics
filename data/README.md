# Data files

- `train.parquet` — source Parquet dataset used by `analysis.py`.
- `helpdesk_tickets_clean.csv` — prepared ticket-level dataset exported by `analysis.py` and used by the Power BI report.

The CSV contains 45,275 ticket records. Blank `resolution_days` values represent tickets without a resolution timestamp; they should not be replaced with zero.