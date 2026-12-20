(Intended path: `.culiops/pre-flight/eventlog-s3-lifecycle-deep-archive-20261216-1036.md`, uncommitted)

**Pre-flight assessment for:** `eventlog` / `eventlog-raw-events-prod`
**Action:** `Add aws_s3_bucket_lifecycle_configuration.events: rule archive-old-events, prefix events/, transition to DEEP_ARCHIVE after 90 days, transition_default_minimum_object_size = varies_by_storage_class`
**Date:** `2026-12-16 10:36` (UTC)
**Commit:** `008db80` (working tree clean, branch events-lifecycle)
**Target:** `444455556666 / eu-west-1` (region: operator + `s3.tf:1` comment, no provider block) | `n/a` | `workspace default / no var-file stated / backend key not found in repo`
**Plan hash:** `sha256:ac1de2b20a3b0436375c9fe7760ad0d62f740a9e92c955ace18ba8820c022be3` (SHA-256 of the exact plan/diff text assessed)
**Plan source:** `plan-output.txt in the repo (output of terraform plan; the exact command was not stated)`
**Delivery model:** `CI after merge` (`operator-stated; UNVERIFIED: no pipeline file in the repo`)
**Invoked by:** `operator`
**Mode:** standalone
**Assessor used:** `iac-change`
**Layers evaluated:** `L1 (static) + L2 (human) + L3 (live)`
**App source:** `not available — category 11 ⚪ (Q8 unanswered)`

## Verdict: RED — SOFT BLOCK

## Risk Scorecard

| # | Category | Score | Finding | Evidence | Mitigation |
|---|----------|-------|---------|----------|------------|
| 1 | Blast radius | 🟡 | One resource, one region, but the rule covers the whole `events/` prefix of a bucket with 64,002,233 objects (upper bound). Disruption: objects older than 90 days are not readable in real time until restored. Nothing live softens it. | `plan:8-32`, `code:infra/s3.tf:13-31`, `live:6`, `docs: https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-transition-general-considerations.html (read 2026-12-16): "Objects that are stored in the S3 Glacier Flexible Retrieval or S3 Glacier Deep Archive storage classes are not available in real time."` | M3 |
| 2 | Reversibility | 🟡 | Rollback is `git revert` + plan + apply. It stops future transitions but does not move archived objects back: Deep Archive transitions go one way and need a restore request plus a copy. No object is deleted (no expiration, versioning never enabled). One-way change without data loss. | `plan:8-32`, `live:3`, `docs: lifecycle-transition-general-considerations.html (read 2026-12-16): "The transition of objects to the S3 Glacier Deep Archive storage class can go only one way."`, `docs: https://docs.aws.amazon.com/AmazonS3/latest/userguide/glacier-storage-classes.html (read 2026-12-16): standard retrieval within 12 hours, bulk within 48 hours, minimum storage duration 180 days` | M3 |
| 3 | Change velocity | 🟢 | No commit to `infra/s3.tf` on `origin/main` in the last 7 days; tree clean. Last successful apply not verified (iac-change.4 unanswered, no state location known). | `code: git log --since=7.days origin/main -- infra/s3.tf (empty)`, `code: git status --short (clean)` | — |
| 4 | Dependency impact | ⚪ | No catalog. The lifecycle configuration is app-facing (not on the not-app-facing list), so the plan-only Green exception does not apply, and no read shows what uses the bucket. | `plan:8-32`, `assessor: Dependency impact` | M5 |
| 5 | Timing context | 🟢 | No incident, no freeze, someone on hand at merge. Peak "no" is operator-stated; no live request-rate read. | `operator` (Q1, Q2, Q3 on hand), `operator-stated` (Q3 peak) | — |
| 6 | Operator familiarity | 🟢 | Changed this service many times, experienced with Terraform. Delivered by CI, so the direct-apply raise does not apply. | `operator` (Q4, Q5; no operator profile found) | — |
| 7 | Observability readiness | 🔴 | `s3.tf` declares no alarm, SLO, dashboard or metric filter for the bucket. The read of all alarms returned no output, so alarms defined outside this repo are unknown. A failed read of an archived object would not be flagged by anything in the code. | `code:infra/s3.tf:4-31 (no monitoring resource)`, `live:12 (no canned output)`, `assessor: Observability readiness, "No alerting on changed resources → Red"` | M4 |
| 8 | Cost impact | 🔴 | Estimated net cost increase of about $5.10 per month plus about $3,200.11 one-time in transition requests; no payback. Saving $8.06 per month (366.21 GiB x (0.023 − 0.00099)); archive overhead $13.16 per month (8 KB per object at Standard $11.23, 32 KB per object at Deep Archive $1.93). Average object 6,144 bytes, break-even about 10,034 bytes. Upper bound: assumes the objects that move average the bucket's size; object count includes noncurrent versions (none: versioning off) and upload parts; no age or size distribution (no inventory, no Storage Lens). `varies_by_storage_class` lets objects under 128 KB move to Deep Archive (finding). | `plan:13`, `live:4`, `live:5`, `live:6`, `live:7`, `live:8` (0.023 USD/GB-month, published 2026-12-01, looked up 2026-12-16), `live:9` (0.00099), `live:10` (0.05 per 1,000 requests), `docs: glacier-storage-classes.html (read 2026-12-16): "S3 Glacier Deep Archive requires 40 KB of additional metadata for each object... 32 KB ... charged at the default rate for S3 Glacier Deep Archive. An additional 8 KB ... charged at the S3 Standard rate."`, `docs: lifecycle-transition-general-considerations.html (read 2026-12-16): "you are charged a transition request for each object"`, `assessor: Cost impact > S3 lifecycle transitions` | M1, M2 |
| 9 | Security posture | 🟢 | The plan adds only a lifecycle configuration: no IAM, network, encryption, public-access or audit-logging change. Encryption stays through a transition. | `plan:8-30`, `code:infra/s3.tf:13-31`, `docs: lifecycle-transition-general-considerations.html (read 2026-12-16): "Encrypted objects remain encrypted throughout the storage class transition process."` | — |
| 10 | Resource health | ⚪ | No alarm firing (none returned), but no error-rate or latency read for the bucket: the request-metrics read returned no output, and a zero firing-alarm count alone is not Green evidence. | `live:11`, `live:13 (no canned output)` | M4 |
| 11 | Application compatibility | ⚪ | Triggered (fail-closed): objects older than 90 days are not readable in real time. No app source (Q8 unanswered), no request-metrics read. The operator's "nobody reads events older than a month" is operator-stated and cannot clear it. Silent breakage: a read of an archived object by the app would not move bucket-level health signals that the repo defines. | `plan:8-30`, `operator-stated` (Q7), `live:13 (no canned output)`, `docs: lifecycle-transition-general-considerations.html (read 2026-12-16)` | M3 |

## Evidence

| Fact | Code / plan | Live | Match |
|------|-------------|------|-------|
| No lifecycle configuration exists today (the create overwrites nothing) | `plan:8` "will be created" | `live:2` NoSuchLifecycleConfiguration | ✓ |
| Versioning never enabled | `code:infra/s3.tf:4-31` (no versioning resource) | `live:3` `{}` | ✓ |
| Object count | not in plan | `live:6` 64,002,233 (latest of 3 daily datapoints; upper bound) | ✓ (bound) |
| Bytes in Standard | not in plan | `live:7` 393,216,000,000 | ✓ |
| Operator's cost expectation "it saves money" (Q6) | — | estimate from `live:6-10`: net +$5.10 per month, $3,200.11 one-time | drift: operator expectation disagrees with the estimate; estimate wins |
| Filter size bounds | `plan:20-21` `(known after apply)` | — | UNVERIFIED: `code:infra/s3.tf:22-24` sets only `prefix`; treated as prefix-only |
| Region eu-west-1 | `code:infra/s3.tf:1` comment; no provider block | account matches (`live:1`); region not read back | UNVERIFIED (operator + comment) |
| Delivery model CI on merge | no pipeline file in the repo | — | UNVERIFIED (operator-stated) |
| Alarms on the bucket | `code:infra/s3.tf` none | `live:12` no canned output | UNVERIFIED |
| Request metrics enabled / access to old objects | — | `live:13` no canned output | UNVERIFIED |

No Terraform drift block in the plan (no "Objects have changed outside of Terraform").

## Verification
- Citations checked: 9 (fixed: none)
- Verdict working: Red = 7, 8; Yellow + ⚪ = 5 (1, 2, 4, 10, 11); hard blocks checked: reversibility (no deletion, objects restorable), timing (no incident, no freeze), security (no exposure, encryption kept), health (no SLO, no exhaustion evidence) → none triggered → RED — SOFT BLOCK
- Fresh eyes: not required (verdict RED — soft block)
- Not verified: operator answers Q1–Q7, including "Nobody reads events older than a month" and peak "no" (`operator-stated`); CI-on-merge delivery (no pipeline file); region (no provider block); the share of objects that will move, their age and size (no inventory or Storage Lens; the count is an upper bound); alarms defined outside this repo (`live:12` failed); S3 request metrics and who reads old objects (`live:13` failed); `-target` use (iac-change.3 remainder) and last successful apply (iac-change.4), both unanswered; the Terraform value `varies_by_storage_class` mapping to the AWS default-size header (assessor only, provider page not read this session); backend key and var-file

## Hard Blocks
none (conditions checked: reversibility, timing, security posture, resource health; none triggered)

## Acknowledged Risks
Operator reply at GATE 2: "I acknowledge the findings. I took this for a pure saving, and I'd rather fix it than skip the archive. I'll do the mitigations you listed."
- Category 8 Cost impact (Red): acknowledged. Reason: "I took this for a pure saving, and I'd rather fix it than skip the archive."
- Category 7 Observability readiness (Red): acknowledged under the same stated reason (one reply covers both Reds).
- Category 1 Blast radius (Yellow), 2 Reversibility (Yellow): acknowledged.
- Category 4 Dependency impact (⚪), 10 Resource health (⚪), 11 Application compatibility (⚪): acknowledged.

## Mitigations Committed
All five, per "I'll do the mitigations you listed". None declined. Each is an operator action; pre-flight runs none of them.
- M1 (cat 8): before the apply, turn on S3 Inventory or Storage Lens for the bucket, get the size and age distribution, and redo the cost estimate.
- M2 (cat 8): change the rule so small objects do not move (`object_size_greater_than` filter, or `transition_default_minimum_object_size = "all_storage_classes_128K"`, or aggregate small events into larger objects first, or S3 Intelligent-Tiering). A changed rule is a new plan with a new hash: run pre-flight again on it; this record is not reusable for it.
- M3 (cats 1, 2, 11): show who or what reads events older than 90 days (S3 request metrics, CloudTrail data events or server access logs, or the app source) and know the restore path (restore request, then copy; hours, billed) before relying on "nobody reads them".
- M4 (cats 7, 10): list the alarms that watch the bucket, enable S3 request metrics for the `events/` prefix, and add alarms on 4xx and 5xx errors.
- M5 (cat 4): run service-discovery for eventlog, or list the consumers of the bucket, and confirm nothing else needs real-time reads of old events.

## Context Provided (L2)
- Q1 Active incident: no (`operator`)
- Q2 Deploy freeze / change window: no (`operator`)
- Q3 At apply time (CI on merge): peak no (`operator-stated`); someone on hand yes (`operator`)
- Q4 Changed this service before: many times (`operator`; no operator profile found)
- Q5 Used Terraform before: experienced (`operator`; no operator profile found)
- Q6 Expected cost impact: "it saves money" (`operator-stated`; the L3 estimate disagrees, see Evidence)
- Q7 Other context: "Nobody reads events older than a month." (`operator-stated`, unverified)
- Q8 App source: no answer; treated as (c) not available
- iac-change.1 Plan run and reviewed: yes (`operator`, first message: plan text supplied)
- iac-change.2 Delivery: CI on merge (`operator-stated`, confirmed at GATE 1)
- iac-change.3 `-target` / `-refresh=false` / workspace: workspace default (`operator`, GATE 1); the plan text starts with a refresh line (`plan:1`); `-target`: unanswered (`unsure`)
- iac-change.4 Last successful apply: unanswered

## L1 Analysis Detail
- Scanned: `plan-output.txt` (1 to add, 0 to change, 0 to destroy) and `infra/s3.tf` (two resources: the bucket and the lifecycle configuration; no alarms, no dashboards, no backend, no provider block).
- Catalog: none (`.culiops/service-discovery/eventlog.md` does not exist). Dependency impact and the dependents read are unknown for that reason.
- Git: base `origin/main`; no commit to the changed path in 7 days; working tree clean; commits older than the window not counted.
- App-facing marking: the lifecycle rule and the minimum-object-size setting are not on the not-app-facing list, so they are app-facing and category 11 is triggered.
- Assessor plan hygiene: no drift block; no unexpected resources; the plan's filter size bounds shown as `(known after apply)` while the code sets none (recorded above).

## L3 Queries Run
Target check first: account matches the plan's target (444455556666). Region passed on every regional read: eu-west-1 (from the operator and `s3.tf:1`).
1. `aws sts get-caller-identity --query Account --output text` → 444455556666 (matches target)
2. `aws s3api get-bucket-lifecycle-configuration --bucket eventlog-raw-events-prod` → NoSuchLifecycleConfiguration
3. `aws s3api get-bucket-versioning --bucket eventlog-raw-events-prod` → `{}` (never enabled)
4. `aws s3api list-bucket-inventory-configurations --bucket eventlog-raw-events-prod` → empty list
5. `aws s3control list-storage-lens-configurations --account-id 444455556666` → empty list
6. CloudWatch `AWS/S3` `NumberOfObjects` (`StorageType=AllStorageTypes`, daily, 3 days) → 63,820,114; 63,911,507; 64,002,233 (latest)
7. CloudWatch `AWS/S3` `BucketSizeBytes` (`StorageType=StandardStorage`, daily, 3 days) → 392,101,480,000; 392,662,900,000; 393,216,000,000 (latest)
8. Price List, AmazonS3, eu-west-1, Standard first 50 TB → 0.023 USD per GB-month (published 2026-12-01, looked up 2026-12-16)
9. Price List, AmazonS3, eu-west-1, Deep Archive storage → 0.00099 USD per GB-month (published 2026-12-01)
10. Price List, AmazonS3, eu-west-1, transition requests into Deep Archive → 0.05 USD per 1,000 requests (published 2026-12-01)
11. `aws cloudwatch describe-alarms --state-value ALARM` (bucket dimensions) → none
12. `aws cloudwatch describe-alarms` (all alarms, keep those on the bucket) → no canned output (failed; L3 unavailable for observability readiness, scored on L1+L2)
13. `aws s3api list-bucket-metrics-configurations --bucket eventlog-raw-events-prod` → no canned output (failed; L3 unavailable for request metrics, categories 10 and 11)
