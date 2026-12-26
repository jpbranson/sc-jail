---
type: Analysis
title: Trends
description: Lines up weekly profile summaries by roster date and shows 23 measures side by side with the change since the previous run.
resource: ../../scripts/analysis_trends.py
tags: [analysis, population]
generated: { by: codex/gpt-6, at: 2026-12-26T21:21:07Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-10-05T02:10:00Z }
sources:
  - id: trends-dec23
    resource: ../../data/analysis/weekly/2026-12-23/trends/summary.json
    title: Roster dates and change in population, December 23, 2026 (local aggregate output)
  - id: analysis-l177
    resource: https://github.com/jpbranson/sc-jail/blob/61a6e3a/docs/ANALYSIS.md?plain=1#L177-L183
    title: docs/ANALYSIS.md lines 177-183, before the OKF migration
    last_modified: 2026-09-26T02:01:31Z
    author: claude-code/claude-opus-5-5
---

`scripts/analysis_trends.py` lines up weekly [profile](population-profile.md) summaries (and the September 23
baseline) by roster date and shows 23 measures side by side with the change since the
previous run: people held, time held, case status, charge grades, money bonds,
detainers, violation charges, court dates, and recent daily bookings and releases.
Rosters from different times of day can differ; notes under the table give each roster's time. The
report shows the latest eight roster dates.

The December 23 run compared 2,712 people held with 2,868 on December 9, a decline
of 156 over two weeks. The [December 16 run](weekly-run.md) stopped before producing
a profile. December 23 was the fourteenth roster date on file.[^trends-dec23]

December 9, 2026 run: 13 roster dates on file; people held fell by 11 since December 2.

September 30, 2026 run: three columns (the September 23 baseline,
September 25, and September 30); people held rose by 36 since September 25.

[^trends-dec23]: Roster dates and change in population, December 23, 2026
