---
type: Decision
title: Store the public index gzipped under a new key
description: The collector writes the public index gzipped as `public/index.json.gz`, about a tenth of the size, and readers use the old `public/index.json` only until the gzipped object exists.
tags: [storage, monitoring, cloud]
decided: 2026-12-17
generated: { by: claude-code/claude-opus-5-6, at: 2026-12-22T21:07:00Z }
sources:
  - id: storage
    resource: ../../src/sc_jail/storage.py
    title: Storage helpers with the index keys, the fallback read, and the slow-write warning
---

Write the public index gzipped as `public/index.json.gz` instead of plain JSON at
`public/index.json` (owner direction). From December 9 to 17, 41 index writes hit Cloud
Storage's 20-second timeout and 39 collector runs ended in HTTP 500; see
[monitoring and limits](../operations/monitoring-and-limits.md). The index was 5.5 MiB, and no
smaller upload timed out. Gzipped, the same index is 0.54 MiB. Why the larger upload stalls is
not known, so this acts on the correlation with size, not on a proven cause.

Nothing is migrated by hand. A reader that finds no gzipped index reads the old one, the
collector's next write creates the gzipped object, and the old object is left in place and no
longer updated. The dashboard uses the old index only until it has held a gzipped one, so a
later failed read keeps the index it holds instead of going back to the day of the change. An
older image resumes from the old object and replays the observations committed since, and
the new code then resumes from the gzipped object the same way; both were run on a
synthetic local archive, not against Cloud Storage.[^storage]

A Cloud Storage write that takes more than five seconds now logs "Slow write of", with the
key, the seconds, and the bytes, so the next investigation can see how long an index upload
takes.[^storage]

The change is judged seven days after it is deployed: HTTP 500s per 100 slots, against 5.2
in the December 9 to 17 window, with under 1 as the target. It was
[deployed on December 21](../deployments/2026-12-21.md) at 20:14 UTC, so the seven days end
on December 28. The [December 22 deployment](../deployments/2026-12-22.md) lowered Scheduler's
retries at 20:57 UTC, which can lower that rate by itself, so count the slots before and after
it separately. The first collection read the old index from Cloud Storage and created the
gzipped object, 547,098 bytes against 5,842,121. The rollback path has still not been run
against Cloud Storage.

Three alternatives were set aside. Retrying the write inside the run is weak: Scheduler's own
retries timed out again within minutes three times, and a timed-out upload can be applied
late and refuse the retry. A 60-second timeout does not fit, because completed runs already
reach 590 of the 600 seconds allowed. Only logging the upload time would explain the cause
but leave the failures.

The limits of this choice: the old object stays in the archive and grows stale, and a
dashboard instance whose first read misses the gzipped index shows the old one until its next
reload, 30 seconds later. The fallback can be removed once the cloud archive and every local
archive hold a gzipped index.

Related: [archive layout](../architecture/archive-layout.md),
[serving the held index during a reload](2026-11-19-serve-held-index-during-reload.md).

[^storage]: Storage helpers with the index keys, the fallback read, and the slow-write warning
