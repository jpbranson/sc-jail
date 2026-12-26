---
type: Source Quality Issue
title: 07:00 UTC roster shrinks mid-scan
description: The IML roster total falls at about 2 a.m. Central (07:00 UTC in daylight time, 08:00 in standard time), apparently in a purge of released records; before November 13, 2026 that slot was often missed.
tags: [iml, population, data-quality]
affects: IML roster
first_seen: 2026-09-20
generated: { by: codex/gpt-6, at: 2026-12-26T21:23:33Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-10-05T02:10:00Z }
sources:
  - id: public-dec26
    resource: ../architecture/archive-layout.md
    title: Public index history and supplemental coverage, read December 26, 2026
  - id: source-quality-l11
    resource: https://github.com/jpbranson/sc-jail/blob/61a6e3a/docs/SOURCE_QUALITY.md?plain=1#L11-L11
    title: docs/SOURCE_QUALITY.md lines 11-11, before the OKF migration
    last_modified: 2026-09-26T02:01:31Z
    author: claude-code/claude-opus-5-5
---

# Issue

The roster total falls at about 2 a.m. Central, apparently while released records are purged.
That is 07:00 UTC in daylight time and 08:00 UTC in standard time. Before November 13, 2026 the
slot often failed completeness checks because the total fell during every attempt.

# Latest evidence

From December 17 to 26 the public index has every 07:00 UTC roster. The 08:00 UTC
roster is missing on December 19–23, during the [IML stalls](iml-five-hour-stalls.md).
The missing slots alone cannot establish that a purge interrupted a scan.

Oct 5 to Dec 16 (public index history in the local archive copy): besides the dates below, the
07:00 slot was missed on Oct 5, 6, 19, 24, 29, and 30 and Nov 2, and on Oct 16 in a
[county outage](iml-server-error-page.md). After the clocks changed on Nov 1 the missed slot was
08:00, on Nov 5, 6, 8, and 11, and the largest average drop in listed records moved from 07:15 to
08:00 UTC. From the November 13 deployment to Dec 16 neither slot was missed, except 08:00 on Dec
10 in a county outage.

Oct 7 to 15: the 07:00 slot was missed on Oct 9, 11, 12, and 13, with every attempt rejected;
on Oct 11 to 13 the total fell by one record between pages in each attempt. It succeeded on
Oct 7, 8, 14, and 15, and on Oct 10 at its third attempt. The 07:15 slot was also missed on
Oct 9 (collector `collection_summary` logs).

Earlier, it failed Sept 20, 21, and 23 only: the Sept 30 panel and collector logs show no 07:00 failure
from Sept 24 to Oct 3; on Oct 4 every scan from 05:22 to 16:15 UTC was rejected
for an unrelated [blank permanent ID](iml-blank-permanent-id.md). The 07:15 slot succeeded
each time the 07:00 slot failed. It
triggered the [population alert](../operations/monitoring-and-limits.md) once (Sept 23
07:05–07:20 UTC).

# Handling

Keep the missed slot; never accept a roster whose already-read pages shifted. Under the
[November 13, 2026 decision](../decisions/2026-11-13-resume-after-verified-roster-change.md),
a scan whose total falls only past the pages already read continues against the new total
after re-reading the last accepted page; a purge inside the pages already read still rejects
the scan. Missed slots are listed in each
[panel's](../analysis/booking-panel.md) `missing-slots.json`.
