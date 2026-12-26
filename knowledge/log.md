# Knowledge bundle update log

## 2026-12-26
* **Update**: Refreshed [source quality](source-quality/index.md) with December 23
  [workbook comparisons](analysis/source-reconciliation.md) and court matches, plus the
  December 26 roster, record-page and court-folder coverage checks.
* **Update**: Checked [Cloud Run and backups](operations/cloud-deployment.md), refreshed
  [rollback options](deployments/retained-images.md) and compared [collector logs](operations/monitoring-and-limits.md)
  with both public histories through December 26 at 20:45 UTC. The seven-day checks remain open.
* **Update**: Added the December 23 [panel](analysis/booking-panel.md), [profile](analysis/population-profile.md),
  [trends](analysis/trends.md), [bond](analysis/money-bond.md) and [court](analysis/court-linkage.md)
  results, updated [ID changes](source-quality/iml-permanent-id-changes.md) and
  [release corrections](source-quality/iml-release-date-relisted.md), and reconciled the two
  [usage projections](cost/measured-usage-2026-12-22.md).
* **Creation**: Recorded the [late retry correction](decisions/2026-12-26-preserve-successful-observations.md)
  and the [December 23 workbook failures](operations/monitoring-and-limits.md). Clarified how
  [collection budgets](decisions/2026-12-22-end-runs-before-next-slot.md) work in the
  [deployment record](deployments/2026-12-22.md), [deployment guide](operations/deploy.md)
  and [architecture](architecture/system.md), including the collector's storage permissions.
* **Update**: Recorded the [December 23 run](analysis/weekly-run.md), the first
  [90-day re-booking readout](analysis/rebooking.md), [record completion times](source-quality/iml-details-fill-in.md)
  used for [length of stay](analysis/length-of-stay.md), and the current
  [review queue](history/next-steps-run-2026-09.md).
* **Update**: Distinguished [absence from one roster](source-quality/iml-xfer-hidden-bookings.md)
  from prior appearances in [source reconciliation](analysis/source-reconciliation.md) and
  the [September milestone](history/2026-09-26-analysis-steps.md). Corrected how
  [roster gaps](source-quality/iml-five-hour-stalls.md) affect arrivals and departures.

## 2026-12-23
* **Update**: Checked the whole bundle against the code, the live Google Cloud project, the local
  archive copy, and the weekly run outputs, and corrected what had gone stale. The main changes:
  the [December 9 results](analysis/weekly-run.md) for the length-of-stay, bond, and court readouts;
  the unrecorded 99-slot [roster outage](source-quality/iml-server-error-page.md) of October 15 to 16;
  the current rate of [rejected scans](source-quality/iml-pagination-shift.md); the
  [2 a.m. Central purge](source-quality/iml-0700-roster-shrinks.md) after the clock change; and the
  count of slots freed from December 9 to 17 in the
  [December 22 decision](decisions/2026-12-22-end-runs-before-next-slot.md), six and not seven.
* **Creation**: Added the [December 22 cost measurement](cost/measured-usage-2026-12-22.md) and
  updated the open [cost questions](questions/index.md) to match.

## 2026-12-22
* **Update**: Recorded the [December 22 deployment](deployments/2026-12-22.md) of the slot-bounded
  run limits and the single Scheduler retry, marked the
  [December 21 record](deployments/2026-12-21.md) superseded, and updated
  [retained images](deployments/retained-images.md),
  [cloud deployment](operations/cloud-deployment.md),
  [monitoring and limits](operations/monitoring-and-limits.md), the
  [stalls issue](source-quality/iml-five-hour-stalls.md), and both decisions it affects.
* **Update**: Added the stalls at 23:00 UTC on December 22 and 00:30 UTC on December 23 to the
  deployment record and the stalls issue, with a one-time test that found the IML site slow from
  another network too.
* **Creation**: Added the [decision](decisions/2026-12-22-end-runs-before-next-slot.md) to end
  each collector run before the next slot starts and to make one Scheduler retry instead of two.
* **Update**: Added the December 22 stalls to the
  [IML roster stalls about every five hours](source-quality/iml-five-hour-stalls.md), and the
  failures from December 21 to 22 to
  [monitoring and limits](operations/monitoring-and-limits.md), where the description of
  Scheduler's retries was also corrected: it retries until both of its limits are reached.

## 2026-12-21
* **Creation**: Added the source-quality issue for the
  [IML roster stalls about every five hours](source-quality/iml-five-hour-stalls.md) since
  December 18, and linked it from [monitoring and limits](operations/monitoring-and-limits.md).
* **Update**: Recorded the [December 21 deployment](deployments/2026-12-21.md) of the gzipped
  public index, including its failed first build, marked the
  [December 9 record](deployments/2026-12-09.md) superseded, and updated
  [retained images](deployments/retained-images.md),
  [cloud deployment](operations/cloud-deployment.md),
  [monitoring and limits](operations/monitoring-and-limits.md), and the
  [decision](decisions/2026-12-17-gzip-public-index.md) with the first gzipped write.
* **Update**: Recorded the collection failures from December 17 to 21 in
  [monitoring and limits](operations/monitoring-and-limits.md): the IML site's read timeouts
  about every five hours from December 18, the slots lost to overrunning retries, and the
  `public/index.json` write timeouts that continue after the index stopped growing.

## 2026-12-17
* **Update**: Recorded the collection failures from December 9 to 17 in
  [monitoring and limits](operations/monitoring-and-limits.md): the December 10 county IML
  outage, the rise in `public/index.json` write timeouts, and the December 17 record-page
  failure. Added the timing of rejected XFER polls to the
  [workbook regeneration issue](source-quality/xfer-two-hour-regeneration.md).
* **Creation**: Added the [decision](decisions/2026-12-17-gzip-public-index.md) to store the
  public index gzipped under a new key, and updated the
  [archive layout](architecture/archive-layout.md).

## 2026-12-09
* **Update**: Recorded the [December 9 deployment](deployments/2026-12-09.md) of the
  record-page parser change, marked the [November 19 record](deployments/2026-11-19.md)
  superseded, and updated [retained images](deployments/retained-images.md),
  [cloud deployment](operations/cloud-deployment.md),
  [monitoring and limits](operations/monitoring-and-limits.md), and the
  [unlabeled-value issue](source-quality/iml-details-unlabeled-inmate-value.md) with the
  record-page check's recovery at 17:34 UTC.
* **Creation**: Added the source-quality issue for the
  [unlabeled value in the Inmate section](source-quality/iml-details-unlabeled-inmate-value.md)
  and the [decision](decisions/2026-12-09-keep-unlabeled-inmate-value.md) to keep it as
  `inmate_unlabeled` (record-page parser version 2); linked both from
  [IML record pages](sources/iml-record-pages.md).
* **Update**: Recorded the December 8 to 9 record-page freshness failure and the collection
  failures from November 19 to December 9 in
  [monitoring and limits](operations/monitoring-and-limits.md).

## 2026-11-19
* **Update**: Recorded the [November 19 deployment](deployments/2026-11-19.md), including
  its rejected first attempt, marked the [November 13 record](deployments/2026-11-13.md)
  superseded, and updated [retained images](deployments/retained-images.md),
  [cloud deployment](operations/cloud-deployment.md),
  [cloud architecture](architecture/system.md),
  [monitoring and limits](operations/monitoring-and-limits.md), and the
  [decision](decisions/2026-11-19-serve-held-index-during-reload.md), which now records the
  dashboard's move to 1 vCPU and its estimated cost.
* **Creation**: Added the [decision](decisions/2026-11-19-serve-held-index-during-reload.md)
  to serve the held index while a dashboard reload waits, raise dashboard concurrency to 4,
  and log slow Cloud Storage reads; noted it in
  [monitoring and limits](operations/monitoring-and-limits.md).
* **Update**: Noted the November 19 dashboard restart (revision
  `sc-jail-dashboard-00014-js9`, same image) in the
  [November 13 deployment](deployments/2026-11-13.md) and
  [cloud deployment](operations/cloud-deployment.md).
* **Update**: Recorded the November 18 dashboard slowdown in
  [monitoring and limits](operations/monitoring-and-limits.md): index reloads on one
  dashboard instance took 21 to 50 seconds, so chart requests queued and failed, while the
  collector stayed healthy.

## 2026-11-13
* **Update**: Recorded the [November 13 deployment](deployments/2026-11-13.md) of the IML
  scan change, marked the [November 11 record](deployments/2026-11-11.md) superseded, and
  updated [retained images](deployments/retained-images.md),
  [cloud deployment](operations/cloud-deployment.md),
  [monitoring and limits](operations/monitoring-and-limits.md), and the
  [pagination-shift issue](source-quality/iml-pagination-shift.md).
* **Creation**: Added the [decision](decisions/2026-11-13-resume-after-verified-roster-change.md)
  to resume an IML scan after a verified roster change. Recorded the investigation behind it
  (booking-number order, where changes land, and replays of archived scans) in the
  [pagination-shift issue](source-quality/iml-pagination-shift.md). Recorded the fixed 30-row
  page size in [IML roster](sources/iml-roster.md). Reworded the handling rule in
  [07:00 UTC roster shrinks](source-quality/iml-0700-roster-shrinks.md) and updated
  [monitoring and limits](operations/monitoring-and-limits.md).
* **Update**: Recorded the November 12 to 13 IML freshness failures in
  [monitoring and limits](operations/monitoring-and-limits.md) and the
  [pagination-shift issue](source-quality/iml-pagination-shift.md): pagination shifts during
  slow evening scans left five roster slots without an observation, two runs hit Cloud
  Storage write timeouts, and the November 11 fix held.

## 2026-11-11
* **Update**: Recorded the [November 11 deployment](deployments/2026-11-11.md) of the
  repeat-visit and supplement-publishing fix, marked the
  [November 2 record](deployments/2026-11-02.md) superseded, and updated
  [retained images](deployments/retained-images.md),
  [cloud deployment](operations/cloud-deployment.md), and
  [monitoring and limits](operations/monitoring-and-limits.md).
* **Update**: Recorded the November 11 record-page, court-report, and repeat-visit freshness
  incident (a slow IML source pushed the repeat-visit history replay past the collector's
  time limit, so finished supplement results went unpublished) and added a repeat-visit
  backlog runbook to [monitoring and limits](operations/monitoring-and-limits.md).

## 2026-11-02
* **Update**: Recorded the [November 2 deployment](deployments/2026-11-02.md) of the
  forecast panel, marked the [October 15 record](deployments/2026-10-15.md) superseded, and
  updated [retained images](deployments/retained-images.md) and
  [cloud deployment](operations/cloud-deployment.md).
* **Creation**: Added the [population time series](analysis/time-series.md) analysis
  (`scripts/time_series.py`, a new weekly-run step), the dashboard's
  [population forecast](measures/population-forecast.md) measure, and the
  [decision](decisions/2026-11-02-dashboard-forecast.md) to show a weekday-adjusted latest-day
  forecast for both sources; updated the [weekly run](analysis/weekly-run.md) and
  [project overview](project.md). Findings through October 27: a weekly cycle of about 50
  people (Monday and Tuesday high, Friday and Saturday low), no usable trend, and a one-day
  forecast miss of about 14 people.
* **Migration**: Moved the bundle from `docs/` to `knowledge/`, keeping each file's Git
  history, and repointed the README, `scripts/check_knowledge.py`, `tests/test_knowledge.py`,
  the fixtures README, and code comments that named the old path; updated
  [maintaining the knowledge bundle](maintaining-knowledge.md). Concept content is unchanged.
  Pre-migration `sources` permalinks (commit `61a6e3a`) and dated records still name the
  `docs/*.md` files that existed at the time.

## 2026-10-15
* **Update**: Merged the [October 6 collector update](deployments/2026-10-06.md) record
  written on October 6 into the reconstructed one, confirming the build commit (`dad628b`)
  and adding the build's test results and the court-report re-parse backlog; updated
  [retained images](deployments/retained-images.md) to match.
* **Verification**: Checked the bundle against the code at `b80fab0`, the live Google Cloud
  project (read-only), collector logs, and Monitoring. Corrected the
  [07:00 UTC roster](source-quality/iml-0700-roster-shrinks.md) (missed again October 9, 11, 12,
  and 13), the [pagination-shift](source-quality/iml-pagination-shift.md) rate, the
  [blank permanent ID](source-quality/iml-blank-permanent-id.md) evidence (and removed a booking
  number from it), alert history in [monitoring and limits](operations/monitoring-and-limits.md),
  court-report storage in [archive layout](architecture/archive-layout.md) and
  [case-data storage](architecture/case-data-storage.md),
  [storage growth](architecture/storage-growth.md), the
  [weekly run](analysis/weekly-run.md) (October runs not recorded here),
  [population profile](analysis/population-profile.md) wording, the narrowed
  [XFER scope decision](decisions/2026-09-19-xfer-jail-report-scope.md), and workspace-specific
  paths in [deployment](operations/deploy.md) and [local setup](operations/local-setup.md).
  Analysis numbers from the September 30 run could not be re-derived on this machine.
* **Update**: Recorded the [October 15 deployment](deployments/2026-10-15.md), the first from
  macOS, and reconstructed the unrecorded [October 6 collector update](deployments/2026-10-06.md)
  from Cloud Run, Cloud Build, and audit logs; updated [retained images](deployments/retained-images.md),
  [cloud deployment](operations/cloud-deployment.md), and [deployment](operations/deploy.md).
* **Creation**: Recorded the October 15 IML outage, which ended with the county server
  answering every request with a stack trace and HTTP 200, and the clearer error it now produces:
  the [source-quality issue](source-quality/iml-server-error-page.md) and an update to
  [monitoring and limits](operations/monitoring-and-limits.md).

## 2026-10-06
* **Update**: Recorded the [October 6 collector deployment](deployments/2026-10-06.md) and
  updated [retained images](deployments/retained-images.md) and the
  [cloud deployment](operations/cloud-deployment.md).
* **Creation**: Quarantined unreadable court-report rows after one unescaped quote kept the
  court-report alert open: the [decision](decisions/2026-10-06-quarantine-unreadable-court-rows.md),
  the [source-quality issue](source-quality/xfer-court-unescaped-quote.md), and updates to
  [XFER court reports](sources/xfer-court-reports.md) and [exports](operations/exports.md).
* **Update**: Recorded why freshness alerts recurred from October 2 to 6 in
  [monitoring and limits](operations/monitoring-and-limits.md), and the latest rate of
  [pagination shifts](source-quality/iml-pagination-shift.md).

## 2026-10-05
* **Verification**: Checked every current-state concept against the live Google Cloud
  project (read-only), the code at `61a6e3a`, and the September 30 weekly analysis run; 101
  of 125 concepts now carry a machine-confirmed `verified` entry (the rest are dated records,
  superseded items, and one open question). Fixed claims that were no longer
  true in [weekly run](analysis/weekly-run.md) (missing usage step),
  [booking panel](analysis/booking-panel.md) and
  [07:00 UTC roster](source-quality/iml-0700-roster-shrinks.md) (the slot has not failed since
  September 23), [retained images](deployments/retained-images.md),
  [deployment](operations/deploy.md) (second gcloud install), and
  [maintaining the bundle](maintaining-knowledge.md) (agent verification rule). Added dated
  September 30 readings to the analyses and source-quality issues, alert history to
  [monitoring and limits](operations/monitoring-and-limits.md), and the
  [September 30 cost measurement](cost/measured-usage-2026-09-30.md).
* **Migration**: Converted all project knowledge into this Open Knowledge Format v0.2 bundle.
  The pre-migration files (`README.md`, `PLAN.md`, `DECISIONS.md`, `FLIGHT_LOG.md`, and
  `docs/*.md` as of commit `61a6e3a`) were split into concepts with frontmatter; each
  concept's `sources` cites the exact original lines, with `last_modified` and `author` taken
  from `git blame`. Added [maintaining the knowledge bundle](maintaining-knowledge.md) and
  `scripts/check_knowledge.py`. Earlier entries were reconstructed from the Git history of the
  pre-migration files; all dates are UTC.

## 2026-10-04
* **Update**: Recorded what the IML/XFER gap is and is not: the September 30
  [reconciliation](analysis/source-reconciliation.md), the
  [XFER-only bookings](source-quality/iml-xfer-hidden-bookings.md), and the
  [IML-held bookings missing from XFER](source-quality/iml-xfer-missing-from-xfer.md).
* **Update**: Recorded the October 4 deployments at [16:06](deployments/2026-10-04-1606.md)
  and [16:24 UTC](deployments/2026-10-04-1624.md).
* **Creation**: Accepted IML roster rows with a blank permanent ID: the
  [decision](decisions/2026-10-04-blank-permanent-id.md), the
  [source-quality issue](source-quality/iml-blank-permanent-id.md), and updates to the
  [IML population](measures/iml-population.md), [repeat visits](measures/repeat-visits.md),
  [booking panel](analysis/booking-panel.md), and [re-booking](analysis/rebooking.md).

## 2026-09-28
* **Update**: Recorded the [September 28 deployment](deployments/2026-09-28.md).

## 2026-09-27
* **Update**: Recorded the [September 27 deployment](deployments/2026-09-27.md).
* **Update**: Documented the `/api/freshness` `health` object for the project tracker in
  [monitoring and limits](operations/monitoring-and-limits.md).

## 2026-09-26
* **Update**: Recorded the [September 26 deployment](deployments/2026-09-26.md).
* **Update**: Documented charts loaded at their displayed width and in-place page refresh in
  [monitoring and limits](operations/monitoring-and-limits.md).
* **Creation**: Added the [weekly analysis run](analysis/weekly-run.md), the staged analyses
  ([length of stay](analysis/length-of-stay.md), [money bond](analysis/money-bond.md),
  [court linkage](analysis/court-linkage.md), [re-booking](analysis/rebooking.md),
  [trends](analysis/trends.md), [reconciliation](analysis/source-reconciliation.md)), the
  [source-quality log](source-quality/index.md), the
  [measured usage and cost](cost/measured-usage-2026-09-26.md), the
  [restore drill](operations/restore-drill-2026-09-26.md), and the
  [next-steps run log](history/next-steps-run-2026-09.md).

## 2026-09-23
* **Creation**: Added the [booking panel](analysis/booking-panel.md) and the staged
  [analysis plan](analysis/plan.md).
* **Creation**: Added the [population profile](analysis/population-profile.md).
* **Update**: Documented the early IML detail refresh in
  [IML record pages](sources/iml-record-pages.md), the
  [configuration](architecture/configuration.md), and the
  [detail-refresh fix deployment](deployments/2026-09-23-detail-refresh-fix.md).
* **Update**: Refreshed setup and cloud operations guidance.
* **Creation**: Added the [technical audit](history/2026-09-23-technical-audit.md) and the
  [0.2.0 release record](deployments/2026-09-23-release-0-2-0.md); updated recovery, backup,
  and storage guidance.

## 2026-09-22
* **Initialization**: First commit of the project's README, plan, decision record, and the
  cloud, storage, case-data, and repeat-visit documents, covering work from 2026-09-19 to the
  [cloud cutover](deployments/2026-09-22-cutover.md).
