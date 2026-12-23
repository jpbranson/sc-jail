# Current

* [December 22 deployment](2026-12-22.md) - Image from main at 95ba4bd that ends each collector run before the next slot starts, with one Scheduler retry instead of two; the current deployment as of December 22, 2026.
* [Retained images and rollback](retained-images.md) - Which container images remain available for rollback under the image cleanup policy, as recorded after the December 22 deployment.

# Superseded

* [December 21 deployment](2026-12-21.md) - Image from main at 63c09e5 that stores the public index gzipped as public/index.json.gz; the deployment from December 21 to December 22, 2026.
* [December 9 deployment](2026-12-09.md) - Image from fix/unlabeled-inmate-value at 903eb7d that keeps an unlabeled Inmate-section value instead of rejecting the record page; the deployment from December 9 to December 21, 2026.
* [November 19 deployment](2026-11-19.md) - Image from fix/dashboard-cached-reload at 6185700 that serves the held index during a dashboard reload and runs the dashboard on 1 vCPU with concurrency 4; the deployment from November 19 to December 9, 2026.
* [November 13 deployment](2026-11-13.md) - Image from main at da316ed that resumes an IML roster scan after a verified roster change; the deployment from November 13 to November 19, 2026.
* [November 11 deployment](2026-11-11.md) - Image from main at e37682f that publishes supplement results before the repeat-visit refresh and bounds its history replay; the deployment from November 11 to November 13, 2026.

* [November 2 deployment](2026-11-02.md) - Image from analysis/time-series-forecast at 89f3ddf that adds the dashboard's population forecast panel; the deployment from November 2 to November 11, 2026.
* [October 15 deployment](2026-10-15.md) - Image from main at b80fab0 that reports county IML server error pages as server errors; the deployment from October 15 to November 2, 2026.
* [October 6 collector update](2026-10-06.md) - Collector-only update at 20:50 UTC on October 6 from commit dad628b that quarantines unreadable court-report rows.
* [October 4, 16:24 UTC deployment](2026-10-04-1624.md) - Image from commit 5ced56f that accepts IML roster rows with a blank permanent ID; its dashboard image served until October 15.
* [October 4, 16:06 UTC deployment](2026-10-04-1606.md) - First October 4 fix that restored the IML roster and record pages while repeat-visit refresh still rejected the blank permanent ID.
* [September 28 deployment](2026-09-28.md) - Image from main at b79b987 that removed dead code, duplicated helpers, and unneeded archive reads without changing collected data or outputs.
* [September 27 deployment](2026-09-27.md) - Image from main at 40394b1 that added a health object to /api/freshness for the project tracker.
* [September 26 deployment](2026-09-26.md) - Image from main at 94dd8c1 that loads dashboard charts once at their displayed width and refreshes an open page in place.
* [September 23 detail-refresh fix](2026-09-23-detail-refresh-fix.md) - Collector-only update at 04:55 UTC on September 23 that queues IML record pages for refresh at 20 hours, ahead of the 24-hour freshness limit.
* [Release 0.2.0 (September 23)](2026-09-23-release-0-2-0.md) - Reliability release adding recovery from committed observations, resumable analytics, narrower permissions, daily backups, and freshness alerts.
* [September 22 cloud cutover](2026-09-22-cutover.md) - Initial Google Cloud deployment and archive migration; 5,858 files were verified before collection started and the local processes were stopped.
