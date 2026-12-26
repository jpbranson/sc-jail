---
type: Source Quality Issue
title: Record pages fill in over the first day or two
description: The December 23 analysis found median delays of 5.8 hours for case entries and 20.3 hours for bond decisions after first listing.
tags: [iml-details, bonds, analysis, data-quality]
affects: IML details
first_seen: 2026-09-25
generated: { by: codex/gpt-6, at: 2026-12-26T21:10:37Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-10-05T02:10:00Z }
sources:
  - id: completion-dec23
    resource: ../../data/analysis/weekly/2026-12-23/length-of-stay/summary.json
    title: Time to case entries and a bond decision (local aggregate output, 2026-12-23)
  - id: source-quality-l25
    resource: https://github.com/jpbranson/sc-jail/blob/61a6e3a/docs/SOURCE_QUALITY.md?plain=1#L25-L25
    title: docs/SOURCE_QUALITY.md lines 25-25, before the OKF migration
    last_modified: 2026-09-26T02:01:31Z
    author: claude-code/claude-opus-5-5
---

# Issue

Record pages fill in over the first day or two. Case entries can precede charge case numbers
and a bond decision (any type other than "Not Assessed"). Grouping by the first page fetched
would miss information that appears later.

# Latest evidence

In the December 23 run, 6,990 bookings had case entries after a median of 5.8 hours
(90% within 20.3 hours), and 6,601 had a bond decision after a median of 20.3 hours
(90% within 40.7 hours). The delays start at first listing and include only bookings that
reached the corresponding milestone.[^completion-dec23]

Bookings first listed Sept 19 to Dec 9: case entries appeared a median of 5.8 hours after first
listing (90% within 20.3 hours) and a bond decision a median of 20.3 hours after (90% within 40.7
hours) (Dec 9 length of stay).

881 bookings first listed Sept 19 to 30: case entries appeared a median of 7.8 hours after first
listing (90% within 20.5 hours) and a bond decision a median of 20.5 hours after (90% within 40.5
hours); 70 had no case entries and 153 no bond decision by the latest roster (Sept 30 length of
stay). For the 526 first listed Sept 19 to 25, 58 had no case entries and 109 no bond decision.

# Handling

Group new bookings by the first page with case entries (charge, detainer) and the first page with a
bond decision (bond), never by the first page fetched. See the
[decision](../decisions/2026-09-26-filled-in-record-page.md) and [length of
stay](../analysis/length-of-stay.md).

[^completion-dec23]: Time to case entries and a bond decision, December 23, 2026
