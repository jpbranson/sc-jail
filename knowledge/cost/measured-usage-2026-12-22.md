---
type: Cost Measurement
title: Measured usage and cost, 2026-12-22
description: The week of December 16 to 22 projects $2.49 a month with the billing account's free allowances and $8.03 without, up from $0.51 and $5.44 on September 30.
tags: [cost, cloud, monitoring]
date: 2026-12-22
generated: { by: codex/gpt-6, at: 2026-12-26T21:21:22Z }
sources:
  - id: weekly-dec23
    resource: ../../data/analysis/weekly/2026-12-23/usage/summary.json
    title: December 23 weekly usage projection (local aggregate output)
  - id: usage-report
    resource: ../../scripts/usage_report.py
    title: Usage report over December 16 to 22, 2026 (UTC), run December 23
  - id: weekly-usage
    resource: ../../data/analysis/weekly
    title: Weekly usage reports, October 7 to December 9, 2026 (local, Git-ignored run output)
---

This repeats the [September 30 measurement](measured-usage-2026-09-30.md) with
[`scripts/usage_report.py`](../../scripts/usage_report.py): daily medians over December 16 to 22
(UTC), projected to an average month at us-central1 list prices, against the
[owner's target](../decisions/2026-09-26-under-5-dollars.md) of under $5 a month. It is a
projection from usage, not a bill.[^usage-report]

| Item | Measured | Per month | Free allowance | Cost if this project gets the allowance | Cost if it does not |
| --- | --- | --- | --- | ---: | ---: |
| Cloud Run CPU and memory | Collector 27,822 billable s/day at 0.25 vCPU; dashboard 774 at 1 vCPU; 512 MiB each | 235,300 vCPU-s; 435,200 GiB-s | 180,000 vCPU-s; 360,000 GiB-s | $1.51 | $6.73 |
| Requests | 120 and 3,476 a day | 109,500 | 2 million | $0.00 | $0.04 |
| Storage | Live 8.12 GB (archive + backup), soft-deleted 22.01 GB, noncurrent 0.21 GB | 28.26 GiB | 5 GiB | $0.47 | $0.57 |
| Storage operations | 2,299 writes, 645 lists, 3,277 reads, 4,607 metadata reads a day | 91,600 Class A; 244,800 Class B | 5,000 A; 50,000 B | $0.51 | $0.56 |
| Container images | 0.32 GiB | 0.32 GiB | 0.5 GiB | $0.00 | $0.03 |
| Scheduler | 1 job | 1 job | 3 jobs | $0.00 | $0.10 |
| **Total** | | | | **$2.49** | **$8.03** |

The [December 23 weekly run](../analysis/weekly-run.md) used the same December 16–22
service window. Its registry measurement was smaller (0.247 GiB), giving $2.49 with
allowances and $8.02 without. The table preserves the earlier measurement.[^weekly-dec23]

- **Collector time is most of it.** It was 20,538 billable seconds a day on September 30 and 21,670
  from December 2 to 8. The last week includes the
  [IML stalls](../source-quality/iml-five-hour-stalls.md), whose timeouts and retries add run time.
  Both services together now use 131% of the free CPU allowance.
- **Storage passed the 5 GiB free allowance.** Most of it is soft-deleted copies kept for seven days.
  The plain `public/index.json`, 5.8 MB and rewritten about four times a run, accounts for roughly 15
  GB of them by calculation. The [gzipped index](../decisions/2026-12-17-gzip-public-index.md) has
  replaced it since December 21, so this should shrink by December 29; that is not measured yet.
- Which column applies is still an [open question](../questions/cost-allowance-case.md).

Weekly projections in between:[^weekly-usage]

| Run | With allowances | Without |
| --- | ---: | ---: |
| October 7 | $0.52 | $5.72 |
| October 14 | $1.24 | $6.78 |
| October 21 | $1.40 | $6.94 |
| October 28 | $1.29 | $6.82 |
| November 4 | $2.17 | $7.71 |
| November 11 | $2.09 | $7.63 |
| November 18 | $1.46 | $7.00 |
| November 25 | $1.88 | $7.41 |
| December 2 | $1.79 | $7.32 |
| December 9 | $1.00 | $6.49 |

[^usage-report]: Usage report over December 16 to 22, 2026 (UTC), run December 23
[^weekly-usage]: Weekly usage reports, October 7 to December 9, 2026
[^weekly-dec23]: December 23 weekly usage projection for December 16 to 22, 2026
