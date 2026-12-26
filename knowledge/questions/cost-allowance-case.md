---
type: Open Question
title: "Which case applies to the $5 target: $2.49 or $8.03 a month?"
description: Measured usage projects $2.49 a month if this project receives the billing account's free allowances and $8.03 if other projects use them first.
tags: [cost, cloud]
raised: 2026-09-26
generated: { by: claude-code/claude-opus-5-6, at: 2026-12-23T03:19:00Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-10-05T02:10:00Z }
sources:
  - id: flight-log-l45
    resource: https://github.com/jpbranson/sc-jail/blob/61a6e3a/FLIGHT_LOG.md?plain=1#L45-L51
    title: FLIGHT_LOG.md lines 45-51, before the OKF migration
    last_modified: 2026-09-26T02:01:31Z
    author: claude-code/claude-opus-5-5
---

Raised in step 6 of the [next-steps run](../history/next-steps-run-2026-09.md), against the
[under-$5 target](../decisions/2026-09-26-under-5-dollars.md).

The [December 22 projection](../cost/measured-usage-2026-12-22.md) is $2.49/month if this project
receives the billing account's free allowances and $8.03 if other projects use them first (Cloud Run
CPU alone $5.65). When this was raised the [two figures](../cost/measured-usage-2026-09-26.md) were
$0.52 and $5.38. The billing account has five billing-enabled projects (this one and four others, not named
here); I did not inspect the others. Check Billing → Reports for this project, grouped by SKU with
credits shown, or say whether the other projects run Cloud Run. No billing export is configured, so
this cannot be read by CLI.

If the allowances are shared, see [how the project could get under $5](./cost-lever.md).

As of December 23, 2026, the question is still open.
