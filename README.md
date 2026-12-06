# Operations SLA Analytics

An exploratory data analytics project examining IT service-desk ticket volumes, resolution times, priority classification, ticket status and operational trends. The project uses Python for data preparation and exploratory analysis and Power BI for the interactive dashboard.

> **Scope note:** The available dataset does not include a documented SLA target or response-time commitment. This project therefore analyses ticket resolution time and operational patterns; it does not claim to calculate formal SLA compliance or breach rates.

## Dashboard preview

The Power BI report is titled **IT Service Desk & Operational Performance Analysis**.

![Operations SLA Analytics dashboard preview](Dashboard/dashboard_preview.png)

The interactive Power BI report is available at `Dashboard/Help_desk_dashboard.pbix`.

## Project objectives

- Understand ticket volume and how it changes over time.
- Examine resolution-time patterns by ticket creation year and month.
- Compare median resolution time across recorded priority levels.
- Assess how many tickets have an unknown or unassigned priority.
- Review the distribution of ticket statuses and resolution outcomes.

## Tools

- **Python** — data inspection, datetime handling, exploratory analysis and preparation of the ticket-level dataset.
- **Pandas** — tabular analysis and CSV export.
- **PyArrow** — Parquet file support.
- **Power BI Desktop** — KPI cards, slicers and interactive visualisations.

## Repository structure

```text
Operations-SLA-Analytics/
├── Dashboard/
│   ├── Help_desk_dashboard.pbix
│   └── dashboard_preview.png
├── data/
│   ├── train.parquet
│   ├── helpdesk_tickets_clean.csv
│   └── README.md
├── docs/
│   ├── analysis_summary.md
│   └── validation-and-limitations.md
├── analysis.py
├── requirements.txt
└── README.md
```

## Data source and attribution

The project uses the **issues** table from *Help Desk Tickets* (version 3), authored by Mohammad Abdellatif and published on Mendeley Data. The Parquet file is the processed `issues` view distributed through the Hugging Face dataset repository.

- Original dataset: [Mendeley Data — Help Desk Tickets, version 3](https://data.mendeley.com/datasets/btm76zndnt/3)
- DOI: [10.17632/btm76zndnt.3](https://doi.org/10.17632/btm76zndnt.3)
- Processed Parquet distribution: [Hugging Face — tasksource/help-desk-tickets](https://huggingface.co/datasets/tasksource/help-desk-tickets)
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

**Citation:** Abdellatif, Mohammad. *Help Desk Tickets*. Mendeley Data, version 3. https://doi.org/10.17632/btm76zndnt.3

The source publisher describes the records as anonymised help-desk data from an international software company, covering January 2007 to March 2023. This project analyses issue metadata; its findings should be interpreted within the limitations described below.

## Data preparation

The Python script:

1. Loads the Parquet dataset with Pandas.
2. Inspects dimensions, columns, missing values, data types and descriptive statistics.
3. Converts ticket creation and resolution timestamps to UTC datetimes.
4. Examines records with missing resolution information and compares actual elapsed time with the supplied workflow-time field.
5. Calculates elapsed resolution time as the difference between resolution and creation timestamps, converted from seconds to days.
6. Filters the dataset to records where `issue_type == "Ticket"`.
7. Adds `resolution_days`, `created_year` and `created_month`, then exports the prepared data to `data/helpdesk_tickets_clean.csv`.

Tickets without a resolution timestamp retain a blank `resolution_days` value. They are not assigned an artificial resolution duration.

## Key findings

The figures below were checked against the prepared CSV included in the project.

| Measure | Finding |
|---|---:|
| Ticket records | 45,275 |
| Tickets with a resolution timestamp | 44,693 |
| Tickets without a resolution timestamp | 582 |
| Median resolution time | 41.73 days |
| Mean resolution time | 873.36 days |
| Tickets with unknown priority | 26,446 (58.4%) |
| Closed tickets | 43,679 (96.5%) |

Additional observations:

- The mean resolution time is much higher than the median, indicating a strongly right-skewed distribution with very long-running tickets.
- The unknown-priority group has a median resolution time of approximately **1,439.41 days**, compared with approximately 3.04–8.01 days across the recorded priority groups. This is an association in the observed data, not evidence that missing priority causes longer resolution.
- April has the highest monthly median resolution time in the prepared data (approximately **137.92 days**).
- The status visual focuses on the five major statuses (Closed, Done, Waiting, Validation and In Progress). These selected categories total 45,144 tickets; the remaining status categories are not represented in that donut.

## Dashboard contents

The report includes:

- Total, resolved and unresolved ticket KPIs.
- Overall median resolution days.
- Ticket distribution by major status.
- Median resolution time by ticket creation year.
- Median resolution time by ticket creation month.
- Ticket volume by creation year.
- Median resolution time by known priority.
- Ticket volume by priority, including unknown priority.
- Issue-priority and created-year slicers.

The yearly resolution chart uses a logarithmic value axis to accommodate the large spread in historical resolution times. The year axis is categorical so individual years can be distinguished. Month names are used for the monthly chart.

## Run the analysis

Use Python 3.10 or later.

1. Clone or download this repository.
2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. From the repository root, run:

   ```bash
   python analysis.py
   ```

The script expects the source file at `data/train.parquet` and writes the prepared CSV to `data/helpdesk_tickets_clean.csv`.

Open `Dashboard/Help_desk_dashboard.pbix` in Power BI Desktop to explore the report. If Power BI asks for a data source location, point it to the prepared CSV in the repository's `data` folder and confirm the model's expected table/column names.

## Limitations and interpretation

- The supplied project files do not document an SLA threshold, so formal SLA compliance cannot be assessed from this analysis alone.
- Resolution time is calculated from creation and resolution timestamps. It is elapsed calendar time, not necessarily working hours.
- The dataset contains a substantial unknown-priority group. Priority comparisons should be interpreted with that missing classification in mind.
- Very long historical tickets strongly affect the mean. The median is used in the dashboard to reduce the influence of extreme values.
- The status donut intentionally displays major statuses rather than every low-frequency status category. The total-ticket KPI remains based on all ticket records.
- The source data is attributed to its original publisher above; consult the source licence before redistributing modified copies.

## Author

**Steven Donkoh**  
GitHub: [@stevendonkoh](https://github.com/stevendonkoh)

## Final Review and Submission Notes

See [Analysis Summary](docs/analysis_summary.md) and [Final Validation and Limitations Review](docs/validation-and-limitations.md) for the recorded data checks, KPI definitions, dashboard design decisions, reproducibility notes, and limitations. No documented SLA target is available, so formal SLA breach rates are not claimed.
