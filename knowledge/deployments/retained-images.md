---
type: Reference
title: Retained images and rollback
description: Which container images remain available for rollback under the image cleanup policy, checked December 26, 2026.
tags: [deployment, cloud, operations]
generated: { by: codex/gpt-6, at: 2026-12-26T21:20:10Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-10-15T16:50:00Z }
sources:
  - id: registry
    resource: https://console.cloud.google.com/artifacts?project=sc-jail-research-20260922
    title: Artifact Registry image digests, tags and cleanup policies, checked December 26, 2026
  - id: cloud-l77
    resource: https://github.com/jpbranson/sc-jail/blob/61a6e3a/docs/CLOUD.md?plain=1#L77-L84
    title: docs/CLOUD.md lines 77-84, before the OKF migration
    last_modified: 2026-10-04T16:37:08Z
    author: claude-code/claude-opus-5-5
---

For rollback, the image before the [December 22 deployment](2026-12-22.md) is the
[December 21 build](2026-12-21.md)
(`sha256:10b23f005598073794ff5523260239ad23a1cd7d20caa124d77e2aef0ab8e025`), built from `main`
at `63c09e5`. The two images read and write the same gzipped index and differ only in the
collection pipeline, so the collector can be rolled back alone. Deploying the older image from
a current checkout keeps Scheduler at one retry; the older setting of two is in
`scripts/deploy_gcp.py` at `63c09e5`.

On December 26, 2026, Artifact Registry held three images.[^registry]

| Build | Digest prefix | Tag |
| --- | --- | --- |
| [December 22](2026-12-22.md) | `d380fa2a` | `latest` |
| [December 21](2026-12-21.md) | `10b23f00` | Untagged |
| [September 23](2026-09-23-detail-refresh-fix.md) | `cab94e32` | `detail-refresh-20260923` |

The [December 9 build](2026-12-09.md) (`4e1c7b62`) has been removed since the December 22
inventory. It used `public/index.json`, which stopped updating on December 21. Rolling back
only the dashboard to that format would show stale data. See the
[decision to gzip the index](../decisions/2026-12-17-gzip-public-index.md).

The cleanup policy keeps the two most recent images and removes other untagged images
over seven days old. Once a newer build pushes the December 21 image out of the newest
two, it can be removed at that age. Tag an image to keep it.

Deploy a retained digest with `--image` as described in
[owner setup and deployment](../operations/deploy.md).

[^registry]: Artifact Registry image digests, tags and cleanup policies, checked December 26, 2026
