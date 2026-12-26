---
type: Analysis
title: Source reconciliation
description: Compares each XFER jail workbook version with the nearest IML roster by exact booking number, including shared fields and bookings only one source lists.
resource: ../../scripts/reconcile_sources.py
tags: [analysis, iml, xfer, data-quality]
generated: { by: codex/gpt-6, at: 2026-12-26T21:23:33Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-10-05T02:10:00Z }
sources:
  - id: reconcile-dec23
    resource: ../../data/analysis/weekly/2026-12-23/reconcile/summary.json
    title: December 23 reconciliation summary (local run output)
  - id: compare
    resource: ../../src/sc_jail/reconcile.py
    title: Aligned roster comparison and prior appearances
  - id: analysis-l185
    resource: https://github.com/jpbranson/sc-jail/blob/61a6e3a/docs/ANALYSIS.md?plain=1#L185-L201
    title: docs/ANALYSIS.md lines 185-201, before the OKF migration
    last_modified: 2026-10-04T17:51:48Z
    author: claude-code/claude-opus-5-5
---

`scripts/reconcile_sources.py` compares each [XFER jail workbook](../sources/xfer-jail-workbook.md) version
([regenerated about every two hours](../source-quality/xfer-two-hour-regeneration.md)) with the [IML roster](../sources/iml-roster.md) observation nearest the workbook's own timestamp,
within 20 minutes, by exact booking number. IML counts a booking as held with a blank or
future release date. It also compares book date, case numbers, detainer, and earliest
court date for bookings both list, and describes the bookings only one source lists by
committing authority, time since booking, and IML location.

For each workbook, `xfer_not_on_roster` counts booking numbers absent from the entire
aligned roster, including its released records. The subset previously observed by IML is
reported separately as `xfer_not_on_roster_seen_before`.[^compare]

The December 23 run aligned 1,105 of 1,139 workbook versions. At 13:33 UTC, XFER
listed 2,801 bookings. Of these, 2,698 were held on the 13:30 IML roster, three were
listed as released and 100 were absent from the roster. Of the 100, 13 had appeared
on a previous roster. A separate 13 of the 2,711 held bookings on IML were absent
from XFER.[^reconcile-dec23]

September 25 (76 of 80 workbook versions aligned): 3,026 bookings were in both sources.
XFER listed 136 bookings absent from the aligned IML roster, all booked more than a week earlier
(92 more than a year); 8 IML-held bookings were missing from XFER. Book dates matched IML
commitment dates for every shared booking and case-number sets matched for 2,913 of
3,026. September 30 (131 of 135 versions aligned): 3,057 in both, 135 only in XFER, and
8 IML-held bookings missing from XFER; book dates again matched for every shared booking.
Many of these bookings were older, active adult cases. The reason for the differences is
unconfirmed. See the source-quality entries on
[XFER bookings absent from the aligned roster](../source-quality/iml-xfer-hidden-bookings.md),
[IML-held bookings missing from XFER](../source-quality/iml-xfer-missing-from-xfer.md), and
[shared fields](../source-quality/iml-xfer-shared-fields.md).

[^compare]: Aligned roster comparison and prior appearances
[^reconcile-dec23]: December 23 reconciliation summary, 2026
