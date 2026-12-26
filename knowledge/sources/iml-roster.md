---
type: Data Source
title: IML roster
description: The public Shelby County IML roster, read 30 records per page with at most two concurrent pages and accepted only when its range, total, and IDs validate.
resource: https://imljail.shelbycountytn.gov/IML
tags: [iml, population]
generated: { by: claude-code/claude-opus-5-6, at: 2026-12-23T03:19:00Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-10-05T02:06:36Z }
sources:
  - id: readme-l145
    resource: https://github.com/jpbranson/sc-jail/blob/61a6e3a/README.md?plain=1#L145-L155
    title: README.md lines 145-155, before the OKF migration
    last_modified: 2026-09-22T16:39:10Z
---

The IML roster supplies the [IML population](../measures/iml-population.md) and links to the
[IML record pages](iml-record-pages.md). Connection behavior shared with XFER is in
[county server connections](county-connections.md).

# Scan

IML reads at most two pages concurrently and validates
each page's exact range and total, and unique result IDs, before accepting
a complete roster. IML returns 30 records per page, so the number of requests
varies with roster size. No request field is known to change that page size. The search form's
only size field is a hidden `quantity`, and on November 13, 2026 a `quantity` of 100 on the
search and on a later page both still returned 30 rows.
Rows are ordered by booking number. When the total changes mid-scan, the scan re-reads the
last accepted page and continues against the new total only if that page is unchanged
([decision](../decisions/2026-11-13-resume-after-verified-roster-change.md)). A change right after
the first page, or a second change before another page is accepted, still rejects the scan. Pages archived
after such a change show the new total in their "of N" range. Its scan has a budget of up to
seven minutes. The population sources share a deadline nine minutes after the run starts or 45
seconds before the slot ends, whichever is sooner
([decision](../decisions/2026-12-22-end-runs-before-next-slot.md)). In a run that starts on time,
a slow IML scan leaves about two minutes for XFER; a late retry can leave none.
IML logs progress every 20 pages and records successful scan duration. A shifted
or incomplete roster is rejected and the last good count remains visible. A county
error page served with HTTP 200 is reported as "IML server error (<exception class>)"
([source-quality issue](../source-quality/iml-server-error-page.md)).

The budget and page concurrency are set by `SCJ_IML_TIMEOUT_SECONDS` and
`SCJ_IML_PAGE_WORKERS` ([configuration](../architecture/configuration.md)).

# Known behaviors

- [Pagination shifts when the total changes mid-scan](../source-quality/iml-pagination-shift.md).
- [The 07:00 UTC roster often shrinks mid-scan](../source-quality/iml-0700-roster-shrinks.md).
- [The roster also lists recently released bookings](../source-quality/iml-lists-recent-releases.md).
- Other roster entries are in the [source-quality log](../source-quality/index.md).
