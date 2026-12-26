---
type: Source Quality Issue
title: Unlabeled value in the Inmate section
description: A record page's Inmate section ends with an unlabeled slot that is usually blank; from parser version 2 a value there is kept as `inmate_unlabeled`, and its meaning is unknown.
tags: [iml-details, data-quality, monitoring]
affects: IML details
first_seen: 2026-11-19
generated: { by: claude-code/claude-opus-5-6, at: 2026-12-23T03:19:00Z }
sources:
  - id: details-parser
    resource: ../../src/sc_jail/iml_details.py
    title: IML record-page parser, version 2
  - id: archive-2026-12-09
    resource: https://console.cloud.google.com/run?project=sc-jail-research-20260922
    title: Collector logs, record-page manifests, and archived pages, read December 9, 2026
---

# Issue

The Inmate section of an IML record page lays its fields out in two columns. Its last row has
no label: one empty cell and one value cell spanning the rest of the row. The page does not
say what the slot holds, so its meaning is unknown. It is normally blank, and a blank row is
ignored. Parser version 1 rejected a page whose slot held a value, with "Unrecognized IML
detail field row", because a value without a label could not be assigned to a field.

# Latest evidence

A different booking's page carried a value in this slot first: 28 attempts failed from November
19, 18:15 to November 21, 01:15 UTC. This was found on December 23 by reading the layout of the
archived unparsed pages.

On December 8 a newly listed booking's page carried a value in this slot. Its first attempt,
in the 23:00 UTC slot, failed, as did each hourly retry until the parser changed: 14 attempts
through 14:03 UTC on December 9, and more until the 16:15 slot. The booking had no parsed
record, so record-page coverage stayed one short (3,083 of 3,084 at 14:15 UTC) and the
record-page freshness check returned 503 throughout;
see [monitoring and limits](../operations/monitoring-and-limits.md). The rejected page was
archived as an unparsed page each time.[^archive-2026-12-09]

A random sample of 300 of the 3,083 pages archived for the December 9 roster all had the slot,
blank. Those pages had all parsed, so the sample shows that the slot is part of the layout,
not how often it holds a value. No other page was failing on December 9.[^archive-2026-12-09]

The same section has a second unlabeled cell, under "State ID" and beside "Citizen". It was
blank in all 300 sampled pages. The parser reads only labeled fields in a row that has any,
so a value there would be dropped without an error; the archived page would still hold it.
"State ID" itself was blank in all 3,083 parsed records.[^archive-2026-12-09]

# Handling

From parser version 2,[^details-parser] an Inmate-section row with no labeled field is not an
error. Its non-empty cell values are kept, as published, in a list named `inmate_unlabeled` on
the record; the key is present only when there is a value, so other records are unchanged and
are not re-archived. An unlabeled row in any other section is still rejected. Private
[record exports](../operations/exports.md) carry the key. No analysis uses it. Treat it as an
opaque string and do not join on it. The
[decision](../decisions/2026-12-09-keep-unlabeled-inmate-value.md) records the alternatives.

Parser version 2 is live since the [December 9 deployment](../deployments/2026-12-09.md). The
17:30 UTC slot that day parsed the page that had been failing, and the record-page check
returned 200 at 17:34 UTC with 3,085 of 3,085 pages fresh; one record then carried
`inmate_unlabeled`.[^archive-2026-12-09]

[^details-parser]: IML record-page parser, version 2
[^archive-2026-12-09]: Collector logs, record-page manifests, and archived pages, read December 9, 2026
