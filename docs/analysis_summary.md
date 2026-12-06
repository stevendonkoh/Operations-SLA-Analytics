# Analysis Summary

## Dataset scope

The prepared CSV contains **45,275 ticket records** and 15 columns. Each row represents a record where `issue_type` is `Ticket`. The ticket creation timestamps range from 15 April 2007 to 14 March 2023.

The prepared file has 45,275 unique `issue_id` values. Resolution time is derived from the difference between `issue_resolution_date` and `issue_created`.

## Resolution-time definition

`resolution_days = (issue_resolution_date - issue_created) / 86,400 seconds`

Rows without a resolution timestamp retain a missing `resolution_days` value. There are 44,693 records with a resolution timestamp and 582 without one.

| Statistic | Resolution days |
|---|---:|
| Median | 41.73 |
| Mean | 873.36 |

The mean is much larger than the median, indicating a strongly right-skewed distribution with very long-running records influencing the average.

## Ticket priority

| Priority | Ticket count | Median resolution days |
|---|---:|---:|
| Unknown | 26,446 | 1,439.41 |
| Medium | 12,667 | 7.18 |
| High | 3,484 | 4.22 |
| Highest | 1,708 | 3.04 |
| Blocker | 576 | 3.59 |
| Low | 368 | 7.67 |
| Lowest | 26 | 8.01 |

Unknown priority accounts for approximately 58.4% of all tickets. Its median resolution time is substantially higher than the medians for recorded priority groups. This is an important data-quality and segmentation finding, but it should not be interpreted as a causal effect of missing priority.

The dashboard keeps Unknown in the ticket-volume-by-priority chart. It is excluded from the median-resolution-by-priority comparison so that the scale remains useful for comparing known priority categories. The unknown group remains documented separately.

## Ticket status

| Status | Count |
|---|---:|
| Closed | 43,679 |
| Done | 1,200 |
| Waiting | 155 |
| Validation | 62 |
| In Progress | 48 |
| Open | 38 |
| Pending Deployment | 36 |
| Resolved | 36 |
| Resolved Under Monitoring | 17 |
| Approved | 1 |
| Cancelled | 1 |
| Reopened | 1 |
| Under Review | 1 |
| **Total** | **45,275** |

The dashboard donut displays the five major categories Closed, Done, Waiting, Validation and In Progress. Together they account for 45,144 tickets. The remaining 131 tickets are in lower-frequency statuses and are omitted from that visual to keep it readable. The KPI total still represents all 45,275 tickets.

## Monthly resolution pattern

| Month | Median days |
|---|---:|
| January | 25.23 |
| February | 28.86 |
| March | 36.73 |
| April | 137.92 |
| May | 94.58 |
| June | 68.24 |
| July | 68.94 |
| August | 47.05 |
| September | 40.03 |
| October | 39.91 |
| November | 27.85 |
| December | 34.00 |

April has the highest monthly median in this dataset. This is descriptive and should be investigated further before attributing it to a process or seasonal cause.

## Yearly pattern

The yearly median resolution time decreases substantially across the observed creation years, from approximately 4,007.93 days in 2007 to 2.91 days in 2023. Because the values span several orders of magnitude, the dashboard uses a logarithmic vertical axis.

The trend is descriptive. Changes in ticket mix, data coverage, workflow practices or historical records may contribute; the supplied files do not establish a single cause.

## Dashboard design choices

- Median is used for resolution-time comparisons because the mean is highly influenced by extreme durations.
- The yearly chart uses a categorical year axis and a logarithmic value axis.
- The monthly chart displays month names in calendar order.
- Unknown priority is included in ticket volume but separated from the known-priority median comparison.
- The status donut focuses on five major categories; the total-ticket KPI is not filtered to those categories.

## Limitations

- No SLA target or service commitment is documented in the supplied project files. Formal SLA attainment or breach rates cannot be calculated from the available information.
- Resolution time is elapsed calendar time, not business-hours time.
- Observed differences between groups are descriptive and do not demonstrate causation.
- The high unknown-priority count limits how representative the known-priority comparison is of the full ticket population.
