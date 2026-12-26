---
type: Reference
title: Monitoring and limits
description: Health and freshness endpoints, uptime alerts, the tracker health object, retry behavior, collector time limits, and known alert patterns.
tags: [monitoring, operations]
generated: { by: codex/gpt-6, at: 2026-12-26T21:20:34Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-10-05T02:10:00Z }
sources:
  - id: collector-dec26
    resource: https://console.cloud.google.com/logs/query?project=sc-jail-research-20260922
    title: Collector POST requests, collection summaries and errors from December 21 to 26, 2026
  - id: history-dec26
    resource: ../architecture/archive-layout.md
    title: Public index history for both population sources, read December 26, 2026
  - id: cloud-l467
    resource: https://github.com/jpbranson/sc-jail/blob/61a6e3a/docs/CLOUD.md?plain=1#L467-L524
    title: docs/CLOUD.md lines 467-524, before the OKF migration
    last_modified: 2026-09-27T21:06:44Z
  - id: courts-parser
    resource: ../../src/sc_jail/courts.py
    title: Court report parser, version 2
---

- `/health` checks the web process. `/api/status` reports source freshness.
  `/api/freshness` returns 503 for failed/overdue population collection or a
  dashboard storage outage. Product checks are available at
  `/api/freshness/iml_details`, `/api/freshness/xfer_courts`, and
  `/api/freshness/repeat_visits`; incomplete supplemental coverage is unhealthy.
  Individual population checks are also available at `/api/freshness/iml` and
  `/api/freshness/xfer`. Repeat analytics is unhealthy if its `through` watermark
  is missing, more than one hour old, or the last refresh reported an error.
  Four five-minute uptime checks alert after sustained failures for 15 minutes.
  A separate log alert watches backup failures. Deployment attaches enabled
  Monitoring notification channels; without one, incidents are console-only.
  The local-compatible `/healthz` alias is retained, but Google's frontend
  returned 404 for that path during deployment; use `/health` for cloud checks.
- `/api/freshness` also carries a `health` object for the project tracker
  (github-project-tracker, DESIGN.md §2), without changing the 200/503 the
  uptime checks use. Each product is a part: "Collecting normally" and
  "Current" read ok; "Coverage incomplete", "Collection failed" and "Delayed"
  warn; "Collection overdue" and "No data" fail. One failed attempt only warns,
  because the tracker ages each `last_success_at` itself (15 minutes expected,
  an hour for repeat visits). The collection is the worse of the two
  population sources, and a storage failure warns.
- After 30 minutes without a successful observation, the dashboard marks that
  source overdue. A scraper exception is displayed immediately.
- XFER's file timestamp is independent of the polling timestamp. A successful
  poll does not imply that the county
  [regenerated its report](../source-quality/xfer-two-hour-regeneration.md).
- Local mode retries population failures once after 60 seconds when the first
  attempt finishes within the slot's first ten minutes. Cloud Scheduler retries until both
  its retry count (one; two before the [December 22 deployment](../deployments/2026-12-22.md))
  and 600 seconds are reached, so a slot whose attempts fail quickly can get more retries than
  the count, and it does not start the next slot while a run or retry is outstanding. The
  [shorter budgets for late starts](../decisions/2026-12-22-end-runs-before-next-slot.md)
  leave time for publication. Slow storage writes can still overrun the slot.
  Successful sources are not fetched again. Supplemental or repeat-analysis failures alone
  do not fail the collector request or trigger these retries; their freshness checks expose
  the problem.
- The collector has bounded source timeouts, a 540-second population budget
  (or 45 seconds before the slot ends, if that is sooner),
  a 600-second request limit, and a 660-second lease with a final commit margin.
- A changing roster can fail completeness validation. That missing interval is
  preferable to a false population change; the next attempt starts a fresh session.
  The 07:00 UTC (2 a.m. Central) IML slot failed this way on September 20, 21,
  and 23 as the roster total fell during every attempt, apparently while released
  records were purged ([source-quality issue](../source-quality/iml-0700-roster-shrinks.md));
  the 07:15 slot succeeded each time. It is not nightly: after the
  cutover it failed on September 23, then on 13 days from October 4 to November 2, and in standard
  time the 08:00 slot failed instead, until November 11. From the 0.2.0 release through September 26
  01:15 UTC, five roster slots were missed at scattered times, and the population alert
  (more than one checker failing for 15 minutes) fired once, for the September 23 07:00
  slot. When
  [pagination shifts](../source-quality/iml-pagination-shift.md) an IML scan can fail (20 to 50 times a
  day until November 13, about 4 to 6 since) and Scheduler retries it, so
  `/api/freshness` returns 503 for about five minutes until the retry succeeds; these blips are
  too short to alert. When every attempt in a slot shifts, the slot is missed and the 503 can
  last long enough to alert. The record-page alert fired twice on
  September 23 during the refresh backlog. No alert change was needed as of September 26.
  From then to October 5, 02:00 UTC, Monitoring recorded seven more population incidents
  (six lasting about ten minutes or less, and one opened at 05:37 UTC on October 4 during the
  [blank permanent ID](../source-quality/iml-blank-permanent-id.md) outage), four record-page
  incidents, one court-report incident, and two repeat-visit incidents. On October 5 that
  population incident and both repeat-visit incidents were still listed as open, although
  every freshness check returned HTTP 200; by October 15 no incident was open.
- From October 2 to October 6, 20:15 UTC, outside the October 4 outage, ten IML roster slots
  were missed after retries (uptime-check results and collector failure records). Seven were
  pagination shifts on every attempt. The population check met its 15-minute alert condition
  from 21:32 and 22:17 UTC on October 5 and 07:07 UTC on October 6, each a run of shifted
  scans. The other three missed slots (October 6, 19:30 to 20:00 UTC) were a county outage:
  the IML site returned HTTP 404 for every attempt, and the check failed from 19:37 to
  20:17 UTC, a genuine alert. The pagination retry behavior was unchanged through November 13.
  A [November 13 decision](../decisions/2026-11-13-resume-after-verified-roster-change.md)
  lets a scan whose total changes only past the pages already read continue instead of
  failing; it is live since the [November 13 deployment](../deployments/2026-11-13.md).
  Such scans log "IML roster total changed from … earlier pages unchanged, scan continues".
- On October 15 eight IML roster slots (14:15 to 16:00 UTC) were missed: two pagination
  shifts, then read timeouts from 14:29 to 16:03 UTC, then, from 16:00 to 16:09 UTC, a Java
  stack trace served with HTTP 200. The 16:15 slot succeeded. Such pages are now reported as
  "IML server error (<exception class>)" rather than a possible layout change
  ([source-quality issue](../source-quality/iml-server-error-page.md)). The outage opened a
  population incident (14:39 to 16:24 UTC) and record-page and repeat-visit incidents (15:22
  and 15:20 to 16:26 UTC). The fault returned at 19:30 UTC the same day, and no roster was collected
  for the 99 slots through 20:00 UTC on October 16. The incidents of that outage were not checked.
- From October 6, 20:15 UTC to October 15, 16:50 UTC, Monitoring recorded 34 incidents, all
  closed: 28 population (one to six a day from October 8, nearly all runs of shifted scans or
  a missed 07:00 slot), three record-page (October 9, 14, and 15), two court-report (October
  7 and 8), and one repeat-visit (October 15). From October 8 to 14, 35 roster slots were
  missed after retries ([pagination shifts](../source-quality/iml-pagination-shift.md)).
- Court-report health ignores a few unreadable rows. On October 6 the
  `xfer_courts` check returned 503 from 10:22 UTC because one row of that day's General
  Sessions calendar had an unescaped quote, which made the whole file
  [unsupported](../source-quality/xfer-court-unescaped-quote.md). From court parser
  version 2,[^courts-parser] rows that are not valid CSV or have the wrong number of fields
  are quarantined: left out of the normalized records (the raw file keeps them) and
  counted as `quarantined_rows` in `/api/coverage`, without changing health. A report with
  more quarantined rows than 1% of its data rows (below 100 data rows, any quarantined row)
  stays unsupported, so the check still returns 503 and alerts.
- On November 11 the record-page and court-report checks alerted (13:12 and 13:14 UTC) and
  the repeat-visit check returned 503, while population collection stayed healthy. IML
  scans had roughly doubled since about 19:00 UTC on November 10 (hourly averages of 250
  to 370 seconds, against about 120), so the 12:00 slot left no time for the repeat-visit
  refresh. With more than one observation queued, the refresh's first key replays that
  UTC day's whole history chain, which took minutes on 0.25 vCPU and ignored the budget.
  Runs then hit Cloud Run's 600-second limit (HTTP 504). The leftover work, frozen by CPU
  throttling until the next request, passed the lease margin, so its final
  `public/index.json` write was refused and the supplement results already committed to
  the archive were never published. A Scheduler retry at 13:41, with the population
  already collected, had time to publish them; Scheduler skipped the 13:45 slot while that
  retry ran. The repeat-visit backlog was cleared by hand at 13:52 (runbook below). The
  code fix publishes the index straight after supplements and stops the history replay at
  the budget; it was [deployed at 14:58 UTC](../deployments/2026-11-11.md).
- From that deployment to 03:00 UTC on November 13 the collector returned 51 HTTP 503s, all
  failed IML attempts and 49 of them logged as
  [pagination shifts](../source-quality/iml-pagination-shift.md); the other two left no error
  text. There were no 504s or lease refusals, and no run reported `analytics_delayed`. Five
  roster slots have no observation: 23:15 UTC on November 12 and 01:45, 02:30, and 02:45 UTC
  on November 13 failed on every attempt, and Scheduler skipped 00:15 while the 00:00 slot's
  second retry ran (00:11 to 00:17). All came after 22:30 UTC, when hourly IML scan averages
  rose from about 130 seconds to 220 to 320, as on the evening of November 10; the evening
  of November 11 stayed near 130. Longer scans give the roster more time to change. At 02:57
  UTC the roster had gone 37 minutes without a success, long enough to alert, while the
  record-page, court-report, and repeat-visit checks returned 200; `/api/freshness/iml`
  returned 200 again at 03:01. Two runs (10:00 and 22:38 UTC on November 12) ended in HTTP
  500 when a `public/index.json` write hit Cloud Storage's 20-second read timeout, each after
  the population was committed. Slow evenings narrow the margin: the median whole-run time on
  November 13 to 03:00 UTC was about 450 seconds, against the 570-second deadline.
- From 15:41 UTC on November 18 the dashboard's charts stopped loading while collection
  stayed healthy. On one dashboard instance (started November 17, 13:11 UTC) each reload of
  `public/index.json` took 21 to 50 seconds instead of under one. The reload runs inside a
  request every 30 seconds, and the dashboard serves one request at a time on one instance,
  so other requests queued and Cloud Run answered them with HTTP 429 or 504 (172 and 7 by
  01:10 UTC on November 19). CPU stayed at 2% to 5% and memory at 45%, and no error
  was logged: the time was spent waiting on Cloud Storage. Response times split into under
  0.3 seconds (817) or 20 seconds and more (420), which matches the 20-second storage
  timeout; which call waited is not known. No deployment or configuration change preceded
  it, the index grew at its usual 65 KB a day, and the same revision had run normally since
  November 13. The collector ran four successful slots an hour throughout, with unchanged
  run times. The four uptime checks passed 20% to 80% of the time from 16:00 UTC, so their
  failures then describe the dashboard, not the data. Billable dashboard time rose from
  about 60 to about 1,500 seconds an hour. The owner replaced the instance at 01:33 UTC on
  November 19 (revision `sc-jail-dashboard-00014-js9`, same image and settings). Straight
  after, the page, the freshness endpoints, and all six charts returned 200, and six chart
  requests sent together finished within 4.4 seconds. Over the next 33 minutes all 100
  dashboard requests returned 200 (median 0.01 seconds, 95th percentile 1.2), and all four
  uptime checks passed from 01:46 UTC. That ties the fault to the one
  instance; its cause inside the instance was not found.
- From the November 19 deployment to the 14:15 UTC slot on December 9 (1,968 slots), the
  archive has no IML observation for six slots (November 20, 14:45; November 27, 15:00 and
  15:30; November 28, 10:15 and 10:30; December 8, 14:00 UTC) and no XFER observation for
  three (November 27, 15:30; December 2, 19:30; December 8, 14:00). Of 121 failed IML
  attempts, 73 were [pagination shifts](../source-quality/iml-pagination-shift.md) (64 of
  them with earlier pages changed), 38 were read timeouts, seven were an incomplete or
  duplicated roster, and three were a short page. All 62 failed XFER attempts were "XFER
  report size is outside the supported range"; the size is not logged, so whether the file
  was empty or over the limit is not known. Twelve collector runs ended in HTTP 500 on a
  Cloud Storage 20-second read timeout, none before November 29 and two a day on December 7,
  8, and 9; the one traced (December 9, 10:30) was the `public/index.json` write after the
  population was committed, and the retry published it. The collector also returned ten
  HTTP 429s, not investigated. The dashboard logged "Previously available index is missing"
  eight times (November 20, 24, and 29, December 3 twice, 6, 8, and 9), also not
  investigated. There were no 504s, no deferred repeat-visit refreshes, no lease refusals,
  and no "Slow read of" warnings.
- From the 23:00 UTC slot on December 8 the record-page check returned 503 while population,
  court-report, and repeat-visit collection stayed healthy. One newly listed booking's page
  had a value in the Inmate section's
  [unlabeled slot](../source-quality/iml-details-unlabeled-inmate-value.md) and failed every
  hourly attempt with "Unrecognized IML detail field row", so coverage stayed at 3,083 of
  3,084. Whether Monitoring opened an incident was not checked. The
  [December 9 decision](../decisions/2026-12-09-keep-unlabeled-inmate-value.md) keeps such a
  value, and the [December 9 deployment](../deployments/2026-12-09.md) made it live at 16:39
  UTC. The page's next hourly attempt, in the 17:30 slot, parsed it, and the check returned
  200 at 17:34 UTC, about 18.5 hours after it began failing. A page that can never be parsed
  keeps this check at 503 for as long as its booking is on the roster.
- From the 14:15 UTC slot on December 9 to the 09:30 UTC slot on December 17 (750 slots), the
  archive has no IML observation for 48 slots and no XFER observation for seven. Thirty-seven
  of the IML slots (December 10, 07:15 to 16:15 UTC) were a county outage: the IML site
  answered `/IML` with HTTP 503 on all 189 attempts from 07:15 to 16:36 UTC, and the 16:30
  slot succeeded on a retry. The overall check returned 503 from 07:16 to 16:41 UTC, the
  record-page check from 07:17 to 18:04, and the repeat-visit check from 08:02 to 16:43, a
  genuine alert. The other 11 IML slots (December 10, 22:45; December 11, 00:15, 00:30,
  15:00, 15:15, 16:30, and 19:30; December 13, 08:30, 08:45, 09:00, and 11:15) and the seven
  XFER slots (December 10, 22:45; December 11, 00:30, 15:15, 16:30, 19:15, and 19:30;
  December 13, 11:15) were missed after retries: pagination shifts on December 11 at 15:00,
  county read timeouts on December 13, and slow scans or storage timeouts on the rest. Six
  slots lost both sources because Scheduler did not start them while the previous slot's
  retries were still running; two third attempts (December 11, 00:35 and 19:30) arrived past
  their quarter hour and were answered at once as expired. Outside the outage, the overall
  check stayed at 503 for 27 to 45 minutes four times (December 11 from 00:24, 15:04, and
  19:24; December 13 from 08:34). Whether Monitoring opened incidents was not checked.
- In the same window, 71 IML attempts failed outside the outage (9.5 per 100 slots, against
  6.1 in the previous window): 34
  [pagination shifts](../source-quality/iml-pagination-shift.md) (32 with earlier pages
  changed), 27 county read timeouts (16 on December 13, 05:30 to 21:30 UTC), three incomplete
  or duplicated rosters, two scans that reached the 420-second budget, one short page, and
  four that were storage failures on an index write (below). Of 19 failed XFER attempts (2.5
  per 100 slots, against 3.2), 13 were "XFER report size is outside the supported range",
  three were read timeouts, two reached the time budget, and one download differed in size
  from the listing. All 13 size failures began 32 to 34 minutes past an odd UTC hour, when
  the county [regenerates the workbook](../source-quality/xfer-two-hour-regeneration.md),
  and 57 of the previous window's 62 were recorded 32 to 35 minutes past an odd hour, so the
  file is probably listed while it is being rewritten; the size is still not logged. The
  repeat-visit refresh was deferred by the execution budget four times (December 10, 22:24;
  December 11, 00:24, 00:54, and 16:24) and caught up without the runbook. There were no 504s
  and no lease refusals.
- In the same window, 41 writes of `public/index.json` hit Cloud Storage's 20-second read
  timeout, and no other object's write did. Thirty-nine ended the run in HTTP 500 (5.2 per
  100 slots, against 12 runs and 0.6 in the previous window; one to eleven a day): 29 after
  a source, six after the supplements, and four after the repeat-visit refresh. Two were on
  a retry that found its source already collected and were recorded as a failed attempt.
  The index is 5.5 MiB, uploaded uncompressed about four times a run; the next largest
  uploads, the record-page checkpoint and the largest archived originals, are about 1 MiB.
  The timeouts were spread over seven collector instances, and the storage client does not
  retry a read timeout, so one 20-second wait ends the run. Why the upload exceeds 20
  seconds is not known. The index's history began on September 19, so it reaches its 90-day
  limit on December 18 and should then stop growing. Twice (December 10, 18:49 and December 15, 17:34 UTC) the retry a minute after a
  timeout read the index and, three seconds later, had its own index write refused with
  HTTP 412. Nothing else writes the index during a run, which suggests the timed-out upload
  was applied only once the instance was serving a request again. Those two runs answered
  409 and the next retry, two minutes later, succeeded. One storage read also failed
  (December 10, 13:45), delaying one repeat-visit refresh. One of the six slots that lost
  both sources (December 10, 22:45) followed such a timeout, whose retry overran the
  quarter hour. The collector also returned one HTTP 429 (December 14, 17:47 UTC, a second Scheduler
  request while the 17:45 run was in progress), and the dashboard logged "Previously
  available index is missing" three times (December 12, 13, and 16) and no "Slow read of"
  warning; neither was investigated further. The
  [December 17 decision](../decisions/2026-12-17-gzip-public-index.md) stores the index
  gzipped, at about a tenth of the size; it was not deployed when this was written.
- The record-page check also returned 503 on December 13 between 08:22 and 10:19 UTC (read
  timeouts on record pages) and on December 17 from 06:03 to 07:02 UTC. On December 17 one
  page failed with "IML detail identity does not match its roster entry" in the 06:00 slot
  and parsed on its hourly retry. The same error failed one page on November 24 and one on
  December 3, each for one pass. "Unrecognized IML detail field row" also failed passes on
  November 19 to 21, before the December 8 failure; one page with the same
  [unlabeled value](../source-quality/iml-details-unlabeled-inmate-value.md) failed 28 times.
- From the 09:45 UTC slot on December 17 to the 19:15 UTC slot on December 21 (423 slots, on
  the December 9 images), the archive has no IML observation for 51 slots (two on December
  18, ten on December 19, 17 on December 20, and 22 on December 21) and no XFER observation
  for 16. The IML site stopped answering for a while about every five hours. Runs of read
  timeouts or scans that reached their time budget began at 16:33 and 21:37 UTC on December
  18, at 07:42, 12:48, 17:37, and 22:28 on December 19, at 03:18, 08:01, 13:31, 18:32, and
  23:31 on December 20, and at 04:50, 08:13, and 15:01 on December 21: 4.7 to 5.5 hours
  apart through 04:50 on December 21, with pagination shifts instead of timeouts in the
  02:00 slot on December 19. They lasted up to 41 minutes, except 08:01 to 10:40 on December
  20, 08:13 to 12:07 on December 21, and 73 minutes from 15:01 on December 21. The cause is
  not known ([source-quality issue](../source-quality/iml-five-hour-stalls.md)). XFER, on another county host, had no read timeout. The daily IML read
  timeout at about 05:30 UTC predates this and goes back to September.
  Of 137 failed IML attempts (32.4 per 100 slots, against 9.5), 92 were county
  read timeouts (49 on the opening search, 41 on a roster page, and two on the re-read after
  a total change; three on December 18, 11 on December 19, 43 on December 20, and 35 on
  December 21), 16 reached the 420-second budget, 25 were
  [pagination shifts](../source-quality/iml-pagination-shift.md) (21 with earlier pages
  changed), three were an incomplete or duplicated roster, and one was a short page.
  Thirty-five IML slots failed on every attempt, 33 of them with a read timeout or budget
  overrun and two (December 18, 15:15; December 19, 02:00) with pagination shifts only. The
  other 16 lost both sources because Scheduler did not start them while the previous slot's
  retries were still running (December 18, 16:45; December 19, 02:15, 07:45, 13:00, and
  22:30; December 20, 03:30, 10:00, and 10:45; December 21, 05:30, 09:30, 10:00, 10:45,
  12:15, 15:45, 16:15, and 17:45); in five of them a third attempt arrived past its quarter
  hour and was answered at once as expired. All ten failed XFER attempts (2.4 per 100 slots,
  against 2.5) were "XFER report size is outside the supported range", nine of them 32 to 33
  minutes past an odd UTC hour and one at 11:47 UTC on December 20; none cost a slot.
- In the same window the overall check returned 503 for 15 minutes or more 17 times (longest
  15:04 to 16:34 UTC on December 21), the record-page check nine times (longest 09:22 to
  12:34 UTC on December 20), and the repeat-visit check four times (longest 47 minutes); the
  court-report check never did. Thirty-one record-page passes failed on a read timeout at
  the opening IML search. The repeat-visit refresh was deferred by the execution budget four
  times (December 19, 17:40; December 20, 14:09; December 21, 10:39 and 17:39) and caught up
  without the runbook. Whether Monitoring opened incidents was not checked. All six
  freshness checks returned 200 at 19:01 UTC on December 21.
- In the same window, 15 writes of `public/index.json` hit Cloud Storage's 20-second read
  timeout and each ended the run in HTTP 500 (3.5 per 100 slots, against 5.2; five on
  December 17, three a day on December 18 to 20, and one on December 21): 11 after a source,
  three after the supplements, and one after the repeat-visit refresh. No failed attempt was
  a storage failure. One retry a minute after a timeout answered 409 (December 20, 23:33
  UTC), as on December 10 and 15. The index stopped growing as expected: the daily backups
  show 67 KB a day through December 18 and 4 to 11 KB a day after, at 5.58 MiB on December
  21, so the timeouts continue at a steady size. The gzip change was not deployed in this
  window; the [December 21 deployment](../deployments/2026-12-21.md) made it live at 20:14
  UTC. The
  collector also returned eight HTTP 429s, each a second Scheduler request while a run was in
  progress. There were no 504s and no lease refusals. The dashboard logged no "Previously
  available index is missing", no "Slow read of" warning, and no 429 or 504.
- From the 19:30 UTC slot on December 21 to the 18:15 slot on December 22 (92 slots, all but
  the first three on the December 21 images), the archive has no IML observation for 14 slots
  and no XFER observation for three (December 21, 21:00; December 22, 02:15 and 03:15), which
  Scheduler did not start while the previous slot's retries were running. The cause was the
  [recurring IML stall](../source-quality/iml-five-hour-stalls.md). Two XFER attempts failed on
  "XFER report size is outside the supported range" (07:34 and 15:32 UTC, each after an odd
  hour) and succeeded on the retry. The daily 05:30 UTC read timeout recurred. The repeat-visit
  refresh was deferred three times (03:09, 13:39, and 13:54 UTC) and caught up without the
  runbook. The collector returned no HTTP 500 and logged no "Slow write of" warning. All
  freshness checks were healthy at 18:34 UTC on December 22.
- **Interim check through the December 26, 20:45 UTC slot.** Collector POST logs show
  no HTTP 500s in the first 99 scheduled slots after the [gzip deployment](../deployments/2026-12-21.md)
  or the next 384 after the [retry change](../deployments/2026-12-22.md). The first window
  had three slots with no request. Every slot from December 22 at 21:00 UTC had both a
  request and a collection summary. The seven-day reviews are due December 28 for HTTP 500s
  and December 29 for skipped slots.[^collector-dec26]
- Of those 384 slots, 362 had IML observations and all 384 had XFER observations in the
  public index.[^history-dec26] On December 23, eight successful workbook collections had
  a late retry with a `HistoryError` and a failed XFER status in the logs. The affected
  slots were 08:15, 08:30, 16:45, 17:00, 17:15, 18:15, 18:30 and 18:45 UTC.[^collector-dec26]
  The December 22 collector could flag a current workbook as failed when the replay
  budget ran out. Check the slot's committed observation and index before counting it
  as missing. See the
  [December 26 correction](../decisions/2026-12-26-preserve-successful-observations.md).
- **Repeat-visit backlog runbook.** When `/api/freshness/repeat_visits` stays 503 and
  collector logs show "Repeat-visit refresh deferred" or "Collector lease is too close to
  expiry": pause the `sc-jail-quarter-hour` Scheduler job, wait until
  `private/collector-lease.json` has expired, run `scripts/update_repeat_visits.py` with
  `SCJ_BUCKET` set (a second run picks up observations past a resumed calculation's
  targets), then resume the job. On a machine where `GOOGLE_APPLICATION_CREDENTIALS`
  names another project's key, unset it for the run so application-default credentials
  apply. The script holds the collector lease and contacts no county source.
- Cloud outages and source outages cannot be backfilled from a live current
  roster. Original observation times are always preserved.
- A warm dashboard retains the last validated aggregate index during a storage
  outage, marks responses stale, and backs off retries. A cold instance without
  cached data returns 503. Since the [November 19 deployment](../deployments/2026-11-19.md) and its
  [decision](../decisions/2026-11-19-serve-held-index-during-reload.md), requests
  that arrive during a reload use the index already held, the dashboard accepts four
  requests at once, and a Cloud Storage read over five seconds logs "Slow read of …" with
  its metadata and download times. Chart output is bounded and cached by index revision,
  range, width bucket, and time bucket. An open page refreshes its text in place every
  60 seconds; each chart is requested once at its displayed width and replaced, after
  it has loaded, only when the index or 5-minute render window changes. Long-range
  change bars aggregate valid observations; gaps are not filled with zeroes.
- Each collection logs a structured `collection_summary` with source status,
  elapsed time, supplemental counts, and repeat-analysis watermark. Observations
  record application/parser versions and a source-content build identifier.

[^courts-parser]: Court report parser, version 2
[^collector-dec26]: Cloud Run collector request and application logs, December 21 to 26, 2026
[^history-dec26]: Public index history for IML and XFER, read December 26, 2026
