---
type: Reference
title: Retained images and rollback
description: Which container images remain available for rollback under the image cleanup policy, as recorded after the December 9 deployment.
tags: [deployment, cloud, operations]
generated: { by: claude-code/claude-fable-5-2, at: 2026-12-09T16:55:00Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-10-15T16:50:00Z }
sources:
  - id: cloud-l77
    resource: https://github.com/jpbranson/sc-jail/blob/61a6e3a/docs/CLOUD.md?plain=1#L77-L84
    title: docs/CLOUD.md lines 77-84, before the OKF migration
    last_modified: 2026-10-04T16:37:08Z
    author: claude-code/claude-opus-5-5
---

For rollback, the image before the [December 9 deployment](2026-12-09.md) is the
[November 19 build](2026-11-19.md)
(`sha256:ae482ae457dcea75169d860f61441eba6d0414878598c974ee0787c3ba8149fe`), built from
`fix/dashboard-cached-reload` at `6185700`. It can serve both services. Its record-page parser
is version 1, so a page with a value in the Inmate section's
[unlabeled slot](../source-quality/iml-details-unlabeled-inmate-value.md) fails again and the
record-page check returns 503 while that booking is on the roster.

As of December 9, 2026, 16:40 UTC, the repository held four images: the December 9 build
(`4e1c7b62…`, tagged `latest`), the untagged November 19 build (`ae482ae4…`), the untagged
image from the November 19 first attempt (`21a09b7d…`), and the
[September 23 image](2026-09-23-detail-refresh-fix.md)
(`sha256:cab94e326b8ca956088a552e329c20f242f44e96d738f3ca859ce805062edb5b`, still tagged
`detail-refresh-20260923`). The [November 13 build](2026-11-13.md) (`d50c9473…`) and the
[November 11 build](2026-11-11.md) (`c2211ebf…`) have been removed. The cleanup policy keeps
the two most recent images and removes other untagged images seven days after they were
built, so `21a09b7d…` can be deleted at the next cleanup run, and `ae482ae4…` once a later
build makes it the third most recent; tag `ae482ae4…` to keep the rollback image.
Deploy a retained digest with `--image` as described in
[owner setup and deployment](../operations/deploy.md).
