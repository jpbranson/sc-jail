---
type: Source Quality Issue
title: XFER bookings absent from the corresponding IML roster
description: About 135 XFER bookings in September 2026 and 110 in early December were absent from the corresponding IML roster, including some listed earlier.
tags: [iml, xfer, population, data-quality]
affects: IML vs XFER
first_seen: 2026-09-19
generated: { by: codex/gpt-6, at: 2026-12-26T21:10:37Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-10-05T02:10:00Z }
sources:
  - id: aligned-reports
    resource: ../../data/analysis/weekly
    title: December 9 and 23, 2026 reconciliation summaries (local aggregate output)
  - id: source-quality-l28
    resource: https://github.com/jpbranson/sc-jail/blob/61a6e3a/docs/SOURCE_QUALITY.md?plain=1#L28-L28
    title: docs/SOURCE_QUALITY.md lines 28-28, before the OKF migration
    last_modified: 2026-10-04T17:51:48Z
    author: claude-code/claude-opus-5-5
---

# Issue

Some XFER booking numbers are absent from the nearest IML roster, even when released
records are included. Some appeared on earlier rosters. The reason for the difference
is unknown. IML record pages show only two locations (`JMS`, `JAILEAST`), so the sources
may cover different facilities.

# Latest evidence

The December 23, 13:33 UTC workbook had 100 bookings absent from the aligned roster.
IML had listed 13 earlier. The other 87 had no earlier appearance in the available
rosters.[^aligned-reports]

The December 9 reconciliation covered 949 aligned workbook versions. Daily medians were
135 to 140.5 in September, 122 to 135 from October 1 to November 14, 112 to 127 in the
rest of November, and 108 to 112 from December 1 to 9. Of the 107 absent from the roster
aligned with the December 9, 13:32 UTC workbook, 15 had appeared earlier and 92 had no
earlier observed listing. Of the 107, 77 were booked more than a year earlier.[^aligned-reports]

Daily medians 135 to 140.5 across 131 aligned workbook versions, Sept 19 to 30. In the Sept 30
13:34 UTC workbook: 135 bookings, 2 ever listed by IML; 134 have no IML row, held or released, with
the same surname and date of birth. All were booked more than a week earlier (91 more than a year,
against a third of shared bookings); 115 have a future court date; 33 include first-degree murder
(24%, against 12% of shared bookings); none were under 18 at booking (IML lists 23 who were);
committing authority mostly Memphis Police (69) and Sheriff (51), none federal or state; 23 marked
with a detainer. Of the 141 absent on Sept 19, 133 were still absent on Sept 30. Six
bookings later appeared on IML (after a median of about three days) and 2 left IML without a
release date while staying on XFER.

# Handling

Count these bookings in [XFER](../measures/xfer-bookings.md). Use only observed IML records
for the [IML population](../measures/iml-population.md) and [panel](../analysis/booking-panel.md).
Keep prior appearances in the panel. A missing listing at one point cannot establish permanent
exclusion. See [source reconciliation](../analysis/source-reconciliation.md).

[^aligned-reports]: December 9 and 23, 2026 reconciliation summaries
