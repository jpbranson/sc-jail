---
type: Source Quality Issue
title: Roster stalls about every five hours
description: IML roster requests stalled roughly every five hours starting December 18, 2026, with no missing slots from December 24 through December 26 at 20:45 UTC.
tags: [iml, availability]
affects: IML roster
first_seen: 2026-12-18
generated: { by: codex/gpt-6, at: 2026-12-26T21:20:34Z }
sources:
  - id: index-history
    resource: ../architecture/archive-layout.md
    title: Scan seconds and pages of every IML observation in the public index, September 22 to December 21, 2026, read December 21
  - id: collector-logs
    resource: https://console.cloud.google.com/run?project=sc-jail-research-20260922
    title: Collector logs and failure records, December 11 to 21, 2026, read December 21
  - id: collector-logs-22
    resource: https://console.cloud.google.com/run?project=sc-jail-research-20260922
    title: Collector and Scheduler logs, December 21, 20:00 to December 22, 18:30 UTC, read December 22
  - id: probe-22
    resource: https://imljail.shelbycountytn.gov/IML
    title: Three requests to the IML site from another network at 23:05 UTC on December 22, 2026, and the collector logs from 22:45 UTC to 02:50 UTC on December 23
---

# Issue

At 16:30 UTC on December 18, 2026 the IML site began stalling about every five hours. Sixteen
stalls began between then and 20:15 UTC on December 21, 4.5 to 5.75 hours apart (mean 5.05):
December 18 at 16:30 and 21:30; December 19 at 02:00, 07:30, 12:45, 17:30, and 22:15;
December 20 at 03:15, 08:00, 13:30, 18:30, and 23:30; December 21 at 04:45, 09:15, 15:00,
and 20:15. The times are the quarter-hour slots whose scans first failed, so each is known
only to within about 15 minutes.[^collector-logs]

The repeat is new. Counting a slot as bad when it has no observation or its scan took more
than 2.2 seconds a page, the bad slots from December 18, 16:00 UTC correlate with themselves
five hours later (0.38, the strongest lag), and 27% of slots were bad. From December 12 to
18 there was no five-hour peak and 5% were bad; from December 1 to 9, 1%.[^index-history]

A stall begins abruptly: the scan in the slot before is usually at normal speed. In the
three stalls traced attempt by attempt (December 20 at 18:30, December 21 at 15:00 and
20:15), it ran in two parts. For 18 to 36 minutes the landing page and opening search
still answered, but the first roster page request timed out on all three tries, so most
attempts ended after about 64 seconds. In the 20:15 stall a scan took 15 to 35 seconds to
start, against a normal 2 to 3; on December 21 at 15:00 the search itself timed out for
the first half hour. Then for roughly 10 to 50 minutes pages came back slowly, and scans
reached 40 to 80 of about 101 pages before the 420-second budget. The
site accepted connections throughout: the failures were read timeouts and budget overruns,
with no refused connection and no HTTP error.[^collector-logs]

From the first failed attempt to the next completed scan took 12 to 63 minutes in 12 of
the 15 stalls with timeouts, and 95 minutes at 15:00 on December 21. The stalls at 08:00 on
December 20 and 09:15 on December 21 lasted about 170 and 182 minutes, with a few scans completing
in between, the first after about 70 minutes. The stall at 02:00 on December 19 showed
[pagination shifts](iml-pagination-shift.md) and no timeout.

Five more stalls began by 18:30 UTC on December 22, at 01:30, 03:00, 08:00, 13:00, and 18:00.
The 03:00 stall came 90 minutes after the one before it, and the next three followed it at
exactly five hours. From the start of the first failed slot to the next completed scan took 63
minutes at 01:30 and 27 to 34 in the others. From 20:15 UTC on December 21, 44 roster attempts
failed: 38 read timeouts (22 on a roster page and 16 in the opening search), three that reached
the time budget, two pagination shifts, and one short page. Ten slots after 21:30 UTC have no
IML observation, two of them never started.[^collector-logs-22]

The next stall began at 23:00 UTC, again five hours after the last. Three attempts failed on read
timeouts, one scan completed at 23:24:04, and then all three attempts of the 23:30 slot timed
out, so the site was not back to normal until the 23:45 slot. Another stall began at 00:30 UTC
on December 23, 90 minutes after that one, as the 03:00 stall had followed the 01:30 one a day
earlier. It lasted until a scan completed at 01:09. The two cost the roster of four slots: 23:00,
23:30, 00:30, and 00:45.[^probe-22]

# What is and is not known

- The cause is not known. No collector change preceded it: the same image ran from December
  9 to December 21, and the stalls continued on the
  [December 21 image](../deployments/2026-12-21.md).
- It does not follow the collector's load. Record pages fetched in the slot before a stall
  ranged from 0 to 80, the batch limit, while the roster scan's own requests are constant.
- The [XFER workbook](../sources/xfer-jail-workbook.md), on another county host, had no read
  timeout in the same days.
- The roster keeps changing. In four stalls where three or more attempts read the total,
  it stayed the same in two and changed in two, and the change in listed records across a gap (from 21
  fewer to 7 more) is ordinary.
- The site is slow for other visitors at the same time, so throttling of the collector's
  addresses is unlikely. At 23:05 UTC on December 22, during a stall, three requests from
  another network got the landing page in 0.3 seconds, the roster search in 48.6, and the
  second roster page in 40.0. All three answers were correct. The collector stops waiting after
  20 seconds, and at 22:45 it had read 99 pages in 151 seconds with two requests at a time.
  This was one test, with no reading from that network outside a stall.[^probe-22]
- The landing page stays fast while roster requests are slow, which points at the roster lookup
  behind the site. That cannot be confirmed from outside.
- One IML read timeout a day at about 11:30 p.m. Central is separate and older. The failure
  records show it at about 04:30 UTC on 31 of the 42 days from September 20 to October 31, and at
  about 05:30 UTC on 44 of the 46 from November 1 to December 16.

# Effect on the data

The early stalls left gaps of 30 to 105 minutes in the roster series, two slots without
an IML observation on December 18, ten on December 19, 17 on December 20, and 26 on
December 21 through 21:30 UTC. The first observation after a gap has blank
[arrivals and departures](../measures/arrivals-departures.md). Those counts require adjacent
successful slots with observations no more than 20 minutes apart. Missed slots cannot be
backfilled. A retry still running at the next boundary can cost both sources another slot
(see [monitoring and limits](../operations/monitoring-and-limits.md)).

The [December 26 check](../operations/monitoring-and-limits.md) found 22 missing IML
observations in 384 slots starting December 22 at 21:00 UTC. The last gap was the
December 23, 22:30 slot. All 276 slots from December 24 through December 26 at 20:45
UTC had an observation. Scans still took more than 2.2 seconds per page in 64 of the
96 slots on December 24, then in just one slot on each of December 25 and 26 through
that cutoff. The earlier five-hour pattern is historical. The cause remains unknown.

# Handling

A stalled attempt fails, the slot is retried, and the freshness checks return 503 until a scan
completes. The [December 22 decision](../decisions/2026-12-22-end-runs-before-next-slot.md) is meant
to keep those retries from costing the next slot. It was
[deployed on December 22](../deployments/2026-12-22.md) at 20:57 UTC, and every slot started
on time in the next two stalls. It does not recover the stalled slots.

[^index-history]: Scan seconds and pages of every IML observation in the public index, September 22 to December 21, 2026, read December 21
[^collector-logs]: Collector logs and failure records, December 11 to 21, 2026, read December 21
[^collector-logs-22]: Collector and Scheduler logs, December 21, 20:00 to December 22, 18:30 UTC, read December 22
[^probe-22]: Three requests to the IML site from another network at 23:05 UTC on December 22, 2026, and the collector logs from 22:45 UTC to 02:50 UTC on December 23
