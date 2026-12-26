---
type: Analysis
title: Re-booking
description: Kaplan-Meier time from a listed release until the same IML permanent ID is booked again, for releases seen during collection.
resource: ../../scripts/rebooking.py
tags: [analysis, repeat-visits]
generated: { by: codex/gpt-6, at: 2026-12-26T21:10:37Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-10-05T02:10:00Z }
sources:
  - id: rebooking-dec23
    resource: ../../data/analysis/weekly/2026-12-23/rebooking/summary.json
    title: Re-booking follow-up and estimates (local aggregate output, 2026-12-23)
  - id: analysis-l248
    resource: https://github.com/jpbranson/sc-jail/blob/61a6e3a/docs/ANALYSIS.md?plain=1#L248-L254
    title: docs/ANALYSIS.md lines 248-254, before the OKF migration
    last_modified: 2026-10-04T16:36:20Z
    author: claude-code/claude-opus-5-5
---

`scripts/rebooking.py` follows each release listed during collection until the same IML
permanent ID is booked again, with Kaplan-Meier estimates. People whose permanent ID was
ever [reassigned](../source-quality/iml-permanent-id-changes.md) are left out (51 of 533 releases on September 25), as are releases of a
booking that [never had a permanent ID](../source-quality/iml-blank-permanent-id.md); both count in `excluded_reassigned_ids`. This covers only this
jail during collection and is not a recidivism rate.

The [December 23, 2026 run](weekly-run.md) was the first to reach the 90-day readout, with up
to 95 days of follow-up. Of 7,751 releases, 1,662 lacked a reliable permanent ID. Among the
6,089 releases followed, 757 had a later booking by the observation date. Allowing for different
follow-up times, the estimated shares booked again were 9.2% within 30 days, 15.2% within
60 days and 19.8% within 90 days. Only 255 releases remained under observation without a
re-booking at day 90.[^rebooking-dec23]

December 9, 2026 run (81 days, still preliminary): 6,542 releases listed during collection, 1,393 of
them left out for a reassigned or missing permanent ID; 565 of the remaining 5,149 were followed by a
new booking of the same person so far, an estimated 9% within 30 days and 15% within 60.

September 30, 2026 run: 850 releases listed during collection, 108 of them
left out for a reassigned or missing permanent ID; 23 of the remaining 742 were followed by
a new booking of the same person so far.

[^rebooking-dec23]: Re-booking follow-up and estimates, December 23, 2026
