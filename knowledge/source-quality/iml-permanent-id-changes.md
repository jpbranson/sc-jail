---
type: Source Quality Issue
title: Permanent person ID can change
description: IML can reassign a booking's permanent person ID, so counts use the ID in effect at each moment.
tags: [iml, population, repeat-visits, data-quality]
affects: IML roster
first_seen: 2026-09-19
generated: { by: codex/gpt-6, at: 2026-12-26T21:21:22Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-10-05T02:10:00Z }
sources:
  - id: source-quality-l12
    resource: https://github.com/jpbranson/sc-jail/blob/61a6e3a/docs/SOURCE_QUALITY.md?plain=1#L12-L12
    title: docs/SOURCE_QUALITY.md lines 12-12, before the OKF migration
    last_modified: 2026-09-26T02:01:31Z
    author: claude-code/claude-opus-5-5
---

# Issue

A booking's permanent person ID can change.

# Latest evidence

The [December 23 panel](../analysis/booking-panel.md) found changes for 1,657 of
10,737 bookings (15%). Earlier counts were 1,421 of 9,685 on December 9, 182 of 4,174
on September 30 and 54 of 3,584 on September 23.

# Handling

[Panel](../analysis/booking-panel.md) keeps a timed ID history; counts use the ID in effect at each
moment. [Repeat-visit counts](../measures/repeat-visits.md) exclude conflicting IDs.
