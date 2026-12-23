---
type: Decision
title: End each run before the next slot starts
description: A collector run ends before its quarter hour does and Scheduler makes one retry instead of two, so a county stall no longer costs the next slot for both sources.
tags: [monitoring, cloud, availability]
decided: 2026-12-22
generated: { by: claude-code/claude-opus-5-6, at: 2026-12-22T21:07:00Z }
sources:
  - id: pipeline
    resource: ../../src/sc_jail/pipeline.py
    title: Collection pipeline with the slot-bounded deadlines
  - id: deploy-script
    resource: ../../scripts/deploy_gcp.py
    title: Deployment script with the Scheduler retry settings
  - id: scheduler-docs
    resource: https://docs.cloud.google.com/scheduler/docs/configuring/retry-jobs
    title: Google Cloud Scheduler documentation, retry jobs, read December 22, 2026
  - id: replay
    resource: https://console.cloud.google.com/run?project=sc-jail-research-20260922
    title: Replay of the retry limits over 1,673 collector runs, December 9 to 22, 2026
---

End every collector run before its quarter hour does, and set Cloud Scheduler to one retry
instead of two (owner direction). Scheduler does not start a slot while the previous slot's run
or retries are outstanding, so a stalled IML site cost the next slot for both sources. From
December 17 to 22 this lost 19 slots, which is every missing XFER observation in that time.

A run's population work now ends 540 seconds after it starts or 45 seconds before the slot
ends, whichever is sooner, and its supplements and repeat-visit refresh end at 570 seconds or
30 seconds before.[^pipeline] A run that starts on time is unaffected; only late retries are
shortened. The margin is 30 seconds because six of 1,673 runs passed their final deadline by up
to 20 seconds. Scheduler started the next slot on time after runs that ended 2 to 6 seconds
before it.[^replay]

Scheduler retries until both the retry count and the 600-second retry duration are
reached,[^scheduler-docs] so quick failures still get more than one retry, and a slot had four
attempts on December 22. With a count of two, a retry could still be waiting when the next slot
came due.[^deploy-script]

Replayed over the recorded runs, the two changes together free all 19 skipped slots from
December 17 to 22 and cut off four roster scans that finished late. From December 9 to 17 they
free seven slots and cut off four scans. In the later window the time limit alone frees 12
slots, and the retry count alone frees 11. The replay shows that a slot could have started, not
that its IML scan would have succeeded.[^replay]

The limits of this choice: a slow scan on a late retry is stopped even when it would have
finished, and a late retry leaves less time for the repeat-visit refresh, which then waits for
the next run. The [stalls](../source-quality/iml-five-hour-stalls.md) themselves continue.

It was [deployed on December 22](../deployments/2026-12-22.md) at 20:57 UTC, so it is judged on
December 29, seven days later: slots that never started because the previous slot was still
running, against 19 in 515 slots, with none as the target.

Related: [monitoring and limits](../operations/monitoring-and-limits.md).

[^pipeline]: Collection pipeline with the slot-bounded deadlines
[^deploy-script]: Deployment script with the Scheduler retry settings
[^scheduler-docs]: Google Cloud Scheduler documentation, retry jobs, read December 22, 2026
[^replay]: Replay of the retry limits over 1,673 collector runs, December 9 to 22, 2026
