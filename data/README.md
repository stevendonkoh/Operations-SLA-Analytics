# Data files

- `train.parquet` — source Parquet table used by `analysis.py`.
- `helpdesk_tickets_clean.csv` — prepared ticket-level dataset exported by `analysis.py` and used by the Power BI report.

The prepared CSV contains 45,275 ticket records. Blank `resolution_days` values represent tickets without a resolution timestamp; they should not be replaced with zero.

## Dataset source and attribution

The source is the **issues** table from the *Help Desk Tickets* dataset (version 3), authored by Mohammad Abdellatif and published on Mendeley Data. The Parquet distribution used for this project is the processed `issues` view published in the Hugging Face dataset repository.

- Original dataset: [Help Desk Tickets — Mendeley Data, version 3](https://data.mendeley.com/datasets/btm76zndnt/3)
- DOI: [10.17632/btm76zndnt.3](https://doi.org/10.17632/btm76zndnt.3)
- Processed Parquet distribution: [tasksource/help-desk-tickets](https://huggingface.co/datasets/tasksource/help-desk-tickets)
- Original dataset licence: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)

**Suggested citation**

Abdellatif, Mohammad. *Help Desk Tickets*. Mendeley Data, version 3. https://doi.org/10.17632/btm76zndnt.3

The original publisher describes the records as anonymised help-desk data from an international software company, covering January 2007 to March 2023. This project uses the issue metadata fields for operational and resolution-time analysis. The analysis and dashboard are the intern's own work; the source data remains attributed to its publisher.
