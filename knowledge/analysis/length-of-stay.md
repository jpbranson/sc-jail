---
type: Analysis
title: Length of stay
description: Kaplan-Meier time from commitment to listed release for bookings first listed after collection began, grouped by the filled-in record page.
resource: ../../scripts/length_of_stay.py
tags: [analysis, iml-details]
generated: { by: codex/gpt-6, at: 2026-12-26T21:21:07Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-10-05T02:10:00Z }
sources:
  - id: length-of-stay-dec23
    resource: ../../data/analysis/weekly/2026-12-23/length-of-stay/summary.json
    title: Length of stay estimates, December 23, 2026 (local aggregate output)
  - id: analysis-l203
    resource: https://github.com/jpbranson/sc-jail/blob/61a6e3a/docs/ANALYSIS.md?plain=1#L203-L219
    title: docs/ANALYSIS.md lines 203-219, before the OKF migration
    last_modified: 2026-09-26T02:01:31Z
    author: claude-code/claude-opus-5-5
---

`scripts/length_of_stay.py` follows bookings first listed after collection began, from the
IML commitment date to the listed release date in whole days, with Kaplan-Meier estimates
([`src/sc_jail/survival.py`](../../src/sc_jail/survival.py)). Held bookings are censored at the latest roster; bookings that
leave without a release date are censored when last seen. A commitment date more than a
week before a booking was first listed marks an older stay, which is excluded.

Groups use the [filled-in record page](../decisions/2026-09-26-filled-in-record-page.md).
The [December 23 analysis](../source-quality/iml-details-fill-in.md) found a median of 5.8 hours
from first listing to case entries and 20.3 hours to a bond decision (any bond type other
than "Not Assessed"). Charge grade and
detainer use the first page with case entries; bond situation and amount use the first
page with a bond decision. Record pages keep being fetched while released bookings stay
listed (a median of 72 hours), so this does not require someone to remain held.

The December 23 run followed 7,400 new bookings for up to 95 days and recorded
6,560 releases. The estimated median stay was two days, with the middle half between
one and seven days. An estimated 66% were still held after one day, 40% after three,
25% after seven and 11% after 30.[^length-of-stay-dec23]

December 9, 2026 run (81 days): 6,352 new bookings, 5,496 released; median stay 2 days (the middle
half between 1 and 8); 67% still held after 1 day, 40% after 3 days, 25% after 7, and 11% after 30.
Released bookings stayed listed a median of 72 hours. The 30-day readout has been ready since the
October 21 run; results by group are in each run's report.

Preliminary (6 days, September 25): 526 new bookings, 256 released; median stay 3 days;
71% still held after 1 day and 40% after 3 days.

September 30, 2026 run (11 days): 881 new bookings, 499 released; median stay
3 days; 73% still held after 1 day and 46% after 3 days. Released bookings stayed listed a
median of 72 hours.

[^length-of-stay-dec23]: Length of stay estimates, December 23, 2026
