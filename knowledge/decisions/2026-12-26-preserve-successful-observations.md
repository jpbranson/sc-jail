---
type: Decision
title: Preserve successful observations on late retries
description: Check the replay deadline only when a committed observation still needs to be applied to a checkpoint or the public index.
tags: [monitoring, availability, storage]
decided: 2026-12-26
generated: { by: codex/gpt-6, at: 2026-12-26T21:20:34Z }
sources:
  - id: recovery
    resource: ../../src/sc_jail/archive.py
    title: Archive reconciliation and checkpoint validation
  - id: tests
    resource: ../../tests/test_pipeline.py
    title: Late retry, slow publication, and incomplete recovery tests
---

Keep the [December 22 collection budgets](2026-12-22-end-runs-before-next-slot.md).
On a late retry, a slow IML scan can use up the replay budget even when the workbook for
that slot is already current. The December 23 logs showed [eight false XFER failures](../operations/monitoring-and-limits.md).

Validate the checkpoint and skip observations already reflected in it and, for population
sources, in the public index. Apply the 30-second replay reserve before reading any remaining
manifest. If time runs out, preserve progress and defer the unfinished replay.[^recovery]

A local test checks that a stalled roster retry leaves the workbook freshness check healthy
during slow writes. A corrupt checkpoint or missing public projection still requires replay.[^tests]
The December 22 image predates this fix.

[^recovery]: Archive reconciliation and checkpoint validation
[^tests]: Late retry, slow publication, and incomplete recovery tests
