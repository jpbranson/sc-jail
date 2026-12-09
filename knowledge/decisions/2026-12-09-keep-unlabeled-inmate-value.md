---
type: Decision
title: Keep an unlabeled Inmate-section value instead of rejecting the page
description: A record page with a value in the Inmate section's unlabeled slot is parsed and the value kept as `inmate_unlabeled`; unlabeled rows in other sections are still rejected.
tags: [iml-details, data-quality, monitoring]
decided: 2026-12-09
generated: { by: claude-code/claude-fable-5-2, at: 2026-12-09T14:50:00Z }
sources:
  - id: details-parser
    resource: ../../src/sc_jail/iml_details.py
    title: IML record-page parser, version 2
---

Parse a record page whose Inmate section has a value in its
[unlabeled slot](../source-quality/iml-details-unlabeled-inmate-value.md), and keep the value
(owner direction). One such page failed every hourly attempt from December 8, 23:00 UTC, left
its booking without a record, and held the record-page freshness check at 503.

The value is stored as published in `inmate_unlabeled`, a list that exists only on records
that have one. Its meaning is unknown, so it is not mapped to a named field. The record-page
parser version became 2; nothing is re-parsed because of it, and it marks which observations
can carry the key.[^details-parser]

Two alternatives were set aside. Counting a repeatedly unparseable page as quarantined, as
[court-report rows](2026-10-06-quarantine-unreadable-court-rows.md) are, would end this kind
of alert for any layout but leave the booking out of the analyses and change what the health
check means. Leaving the parser alone would clear only when the booking left the roster.

The limit of this choice: only rows without a labeled field, and only in the Inmate section,
are accepted, whatever number of values they hold. Any other unfamiliar layout will again fail
its page and the check, which is intended, so a layout change is not hidden.

Related: [IML record pages](../sources/iml-record-pages.md),
[monitoring and limits](../operations/monitoring-and-limits.md).

[^details-parser]: IML record-page parser, version 2
