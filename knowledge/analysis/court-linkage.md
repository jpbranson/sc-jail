---
type: Analysis
title: Court linkage
description: Joins pending hearings by booking number and calendars and indictments by exact case number to measure match rates, court-date changes, and indictment timing.
resource: ../../scripts/court_linkage.py
tags: [analysis, courts, xfer-courts]
generated: { by: codex/gpt-6, at: 2026-12-26T21:21:07Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-10-05T02:10:00Z }
sources:
  - id: courts-dec23
    resource: ../../data/analysis/weekly/2026-12-23/courts/summary.json
    title: Court report matches and indictment timing, December 23, 2026 (local aggregate output)
  - id: analysis-l234
    resource: https://github.com/jpbranson/sc-jail/blob/61a6e3a/docs/ANALYSIS.md?plain=1#L234-L246
    title: docs/ANALYSIS.md lines 234-246, before the OKF migration
    last_modified: 2026-09-26T02:01:31Z
    author: claude-code/claude-opus-5-5
---

`scripts/court_linkage.py` joins the latest [pending-hearings report](../sources/xfer-court-reports.md) to bookings by exact
booking number, and every archived calendar and indictment version by exact [case number](../source-quality/case-number-formats.md).
It classifies changes in each booking's earliest listed court date and measures time from
commitment to indictment, by the status of the indicted case itself
([decision](../decisions/2026-09-26-keep-sentenced-definition.md)).

Match rates (September 25): 518 of 519 pending-hearing rows matched to a booking list that
case on the booking's record; the report listed 327 of 3,027 held bookings. 1,223 held
bookings had a case on a Criminal Court calendar during collection and 586 on a General
Sessions calendar. Most [court-date changes](../source-quality/iml-details-court-date-changes.md) (1,212) are a passed date replaced by a new one,
a median of 10 days later; the daily record refresh cannot tell a continuance from a
scheduled next step.

The December 23 pending-hearings report contained only ten rows. Two matched a
booking and both listed the case on its record. The report covered two of 2,712 held
bookings. Across all archived calendar versions, 1,824 held bookings had a case on a
Criminal Court calendar and 776 on a General Sessions calendar. There were 15,206
passed dates replaced by a new date (median 13 days later) and 22 resets before the
hearing. Indictments during the stay came a median of 128 days after commitment for
163 bookings present at the start. The 12 newer bookings with an indictment during
the stay (median 61 days) still give little evidence about timing for new bookings.[^courts-dec23]

December 9, 2026 run (81 days): 896 of 900 pending-hearing rows matched to a booking list that case
on the booking's record, and the report listed 521 of 2,869 held bookings; 1,944 held bookings had a
case on a Criminal Court calendar and 818 on a General Sessions calendar; 13,049 passed dates were
replaced (a median of 13 days later) against 16 resets before the hearing. The 28-day readout has
been ready since the October 21 run. Indictment came a median of 127 days after commitment for 148
bookings already held when collection began; only 7 newer bookings have one (median 35 days), too few
to describe new cases.

September 30, 2026 run: 638 of 639 pending-hearing rows matched to a booking
list that case on the booking's record, and the report listed 406 of 3,066 held bookings;
1,429 held bookings had a case on a Criminal Court calendar and 634 on a General Sessions
calendar; 1,891 passed dates were replaced (a median of 9 days later) against 3 resets
before the hearing; 55 bookings matched an indictment list, 52 with the indicted case open.

[^courts-dec23]: Court report matches and indictment timing, December 23, 2026
