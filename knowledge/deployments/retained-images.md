---
type: Reference
title: Retained images and rollback
description: Which container images remain available for rollback under the image cleanup policy, as recorded after the December 21 deployment.
tags: [deployment, cloud, operations]
generated: { by: claude-code/claude-fable-5-2, at: 2026-12-21T20:22:00Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-10-15T16:50:00Z }
sources:
  - id: cloud-l77
    resource: https://github.com/jpbranson/sc-jail/blob/61a6e3a/docs/CLOUD.md?plain=1#L77-L84
    title: docs/CLOUD.md lines 77-84, before the OKF migration
    last_modified: 2026-10-04T16:37:08Z
    author: claude-code/claude-opus-5-5
---

For rollback, the image before the [December 21 deployment](2026-12-21.md) is the
[December 9 build](2026-12-09.md)
(`sha256:4e1c7b62e89bc136153da6aa9da8ee0bd4ba1c3044e514163e2539d211872419`), built from
`fix/unlabeled-inmate-value` at `903eb7d`. Roll both services back together. That image reads
and writes `public/index.json`, which the December 21 collector no longer updates: a
dashboard rolled back alone shows an index that stopped on December 21, and a collector
rolled back resumes from that object and replays the observations committed since. See the
[decision to gzip the index](../decisions/2026-12-17-gzip-public-index.md).

As of December 21, 2026, 20:14 UTC, the repository held four images: the December 21 build
(`10b23f00…`, tagged `latest`), the untagged December 9 build (`4e1c7b62…`), the untagged
[November 19 build](2026-11-19.md) (`ae482ae4…`), and the
[September 23 image](2026-09-23-detail-refresh-fix.md)
(`sha256:cab94e326b8ca956088a552e329c20f242f44e96d738f3ca859ce805062edb5b`, still tagged
`detail-refresh-20260923`). The image from the November 19 first attempt (`21a09b7d…`) has
been removed. The cleanup policy keeps the two most recent images and removes other untagged
images seven days after they were built, so `ae482ae4…` can be deleted at the next cleanup
run, and `4e1c7b62…` once a later build makes it the third most recent; tag `4e1c7b62…` to
keep the rollback image.
Deploy a retained digest with `--image` as described in
[owner setup and deployment](../operations/deploy.md).
