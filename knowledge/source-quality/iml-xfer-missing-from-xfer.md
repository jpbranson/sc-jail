---
type: Source Quality Issue
title: IML-held bookings missing from XFER
description: Some bookings shown as held by IML are missing from the XFER workbook even when they first appeared more than two hours earlier.
tags: [iml, xfer, data-quality]
affects: IML vs XFER
first_seen: 2026-09-19
generated: { by: codex/gpt-6, at: 2026-12-26T21:23:33Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-10-05T02:10:00Z }
sources:
  - id: source-quality-l29
    resource: https://github.com/jpbranson/sc-jail/blob/61a6e3a/docs/SOURCE_QUALITY.md?plain=1#L29-L29
    title: docs/SOURCE_QUALITY.md lines 29-29, before the OKF migration
    last_modified: 2026-10-04T17:51:48Z
    author: claude-code/claude-opus-5-5
---

# Issue

The [two-hour refresh](./xfer-two-hour-regeneration.md) alone does not explain why some
bookings shown as held by IML are absent from XFER.

# Latest evidence

In the [December 23 comparison](../analysis/source-reconciliation.md) at 13:33 UTC,
13 bookings held on the aligned roster were absent from XFER. None first appeared in
the preceding two hours. Daily medians ranged from 12 to 14 over December 17–23.

8 in the Sept 30 13:34 UTC comparison (0 first listed in the prior two hours; 6 at `JMS`, 2 at
`JAILEAST`); daily medians 8 to 11 through Sept 30.

# Handling

The weekly [reconciliation](../analysis/source-reconciliation.md) counts these bookings
separately and leaves each source's totals intact.
