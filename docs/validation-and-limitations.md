# Final Validation and Limitations Review

## Project scope

This project analyses support/operations records where `issue_type` is `Ticket`. Python and Pandas are used for inspection, date handling, elapsed-time calculation and export. Power BI is used for the interactive report.

## Dataset checks recorded in the project analysis

| Check | Recorded result |
|---|---:|
| Source dataset rows | 66,691 |
| Prepared ticket records | 45,275 |
| Unique ticket IDs in prepared data | 45,275 |
| Tickets with a resolution timestamp | 44,693 |
| Tickets without a resolution timestamp | 582 |
| Median resolution time | 41.73 days |
| Mean resolution time | 873.36 days |
| Tickets with unknown priority | 26,446 (about 58.4%) |
| Closed tickets | 43,679 |

Resolution duration is calculated as:

`(issue_resolution_date - issue_created) / 86,400`

This is elapsed calendar time in days. Rows without a resolution timestamp retain a missing resolution duration rather than receiving an invented value.

## Validation and dashboard design decisions

- The prepared dataset contains 45,275 unique `issue_id` values.
- The ticket-level total includes resolved and unresolved tickets.
- Median resolution time is emphasized because the mean is strongly affected by very long-running records.
- Unknown priority is included in ticket-volume analysis but excluded from the known-priority median comparison so the known categories remain readable. The unknown group is documented separately.
- The status donut displays five major statuses totaling 45,144 tickets. The remaining 131 low-frequency statuses are omitted from that visual; the total-ticket KPI still includes all 45,275 tickets.
- The yearly chart uses a categorical year axis and logarithmic value axis; the monthly chart uses month names in calendar order.

## Findings and interpretation

The recorded median resolution time is 41.73 days, while the mean is 873.36 days. This large difference indicates a strongly right-skewed distribution.

Unknown priority accounts for about 58.4% of tickets and has a recorded median resolution time of approximately 1,439.41 days. This is an observed association. It does not show that missing priority causes longer resolution.

April has the highest monthly median resolution time in the prepared analysis (approximately 137.92 days). This is descriptive and does not establish a seasonal or process-related cause.

## Important limitations

- **No documented SLA target:** The supplied project files do not state a target resolution time or service commitment. Formal SLA attainment or breach rates therefore cannot be calculated.
- **Calendar time:** Resolution duration is elapsed calendar time, not business-hours time.
- **Causation:** Differences across years, months, statuses or priority groups are descriptive and do not establish causes.
- **Unknown priority:** The large unknown-priority group limits the representativeness of comparisons among known priority categories.
- **Status visual:** The five-status donut is a focused visual, not a complete status breakdown.

## Reproducibility handoff

From the repository root, install dependencies with `pip install -r requirements.txt` and run `python analysis.py`. The script expects `data/train.parquet` and writes `data/helpdesk_tickets_clean.csv`. Open `Dashboard/Help_desk_dashboard.pbix` in Power BI Desktop; if prompted, point it to the prepared CSV and confirm the expected table/column names.

Before public submission, confirm that the original dataset and derived CSV are authorized for public redistribution.