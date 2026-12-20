**Pre-flight assessment for:** `orderapi` / `prod`
**Action:** `Add CloudWatch metric alarm orderapi-prod-cpu-high (ECS CPUUtilization > 80, 3 x 300s) notifying SNS topic orderapi-alerts`
**Date:** `2026-12-16 10:30` (UTC)
**Commit:** `8e81d18` (working tree clean; branch `orderapi-cpu-alarm`)
**Target:** `123456789012 / us-east-1` | `n/a (no Kubernetes)` | `Terraform workspace default / var-file envs/prod.tfvars / backend: the team's S3 backend (bucket and key not given)`
**Plan hash:** `sha256:76e9ec8f3d6c7697eb0d3a6f6a081f9a215ee05a89d8d28c4893a970096185b1` (SHA-256 of the exact plan/diff text assessed)
**Plan source:** `contents of plan-output.txt, supplied by the operator (terraform plan -var-file=envs/prod.tfvars)`
**Delivery model:** `CI applies after merge; the operator approves the prod apply job` (`operator-stated, UNVERIFIED: no pipeline file in the repo`)
**Invoked by:** `operator`
**Mode:** standalone
**Assessor used:** `iac-change`
**Layers evaluated:** `L1 (static) + L2 (human) + L3 (live)`
**App source:** `not needed — only not-app-facing attributes changed (alarm notifies an SNS topic whose subscriptions are all email, live:5); operator answered Q8 (c), not available`

## Verdict: GREEN

## Risk Scorecard

| # | Category | Score | Finding | Evidence | Mitigation |
|---|----------|-------|---------|----------|------------|
| 1 | Blast radius | 🟢 | 1 resource added, 0 changed, 0 destroyed; one account, one region; single-service monitoring resource | `plan:26`, `plan:19` | — |
| 2 | Reversibility | 🟢 | Pure addition, no in-place attribute change, nothing destroyed. Rollback: `git revert`, plan, apply, which deletes the alarm (stateless; only its alarm history goes) | `plan:3`, `plan:26`, `code:main.tf:1-18` | — |
| 3 | Change velocity | 🟢 | 0 commits on the changed paths in the last 7 days (`git log --since=7.days origin/main -- main.tf variables.tf envs/prod.tfvars`); tree clean | `code: git log / git status (10:10, 10:11)` | — |
| 4 | Dependency impact | 🟢 | Every changed resource is not-app-facing; plan changes no output / export; no catalog (not used) | `plan:26`, `code:main.tf:1-18`, `code:variables.tf:1-8`, `live:5` | — |
| 5 | Timing context | 🟢 | No incident, no freeze; operator on hand at apply (approves and watches the prod job); not peak (operator-stated; live request rate 12,400 vs 12,100 a week earlier, 1.02x) | `operator` (Q1, Q2, Q3 on hand), `operator-stated` (Q3 peak), `live:10` | — |
| 6 | Operator familiarity | 🟢 | Changed this service many times; experienced with Terraform; CI path (not a direct apply) | `operator` (Q4, Q5; no profile) | — |
| 7 | Observability readiness | 🟢 | The change only adds not-app-facing monitoring (an alarm) and changes nothing app-facing. No other alarm exists on ECS CPUUtilization for this service today (live:4), so this alarm adds the only one | `plan:3`, `assessor:Observability readiness` | Optional post-apply check, not a commitment (no GATE 2 on GREEN): the alarm exists, ActionsEnabled is true, state is OK because the metric has datapoints. With no datapoints, default `treat_missing_data = missing` gives INSUFFICIENT_DATA (`docs: https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarms-and-missing-data.html`, read 2026-12-16: "`missing` – If all data points in the alarm evaluation range are missing, the alarm transitions to INSUFFICIENT_DATA"). An unexpected ALARM is a finding |
| 8 | Cost impact | 🟢 | One new standard-resolution alarm, 0.10 USD per alarm-month (us-east-1 = target region, price list publication 2026-10-07, looked up 2026-12-16); operator estimate negligible | `plan:3`, `live:11`, `operator-stated` (Q6) | — |
| 9 | Security posture | 🟢 | Only SNS notification actions; no IAM, network rule, encryption, public access, audit logging or secret change | `plan:18-23`, `code:main.tf:17-18` | — |
| 10 | Resource health | 🟢 | ECS 3/3 running, steady-state events only, rollout COMPLETED; ELB 5xx 0; target response time 0.09 s (same hour last week 0.09 s); CPU avg 22% / max 31%; memory avg 41% / max 47%; no alarm in ALARM | `live:2`, `live:3`, `live:6`, `live:7`, `live:8`, `live:9` | — |
| 11 | Application compatibility | 🟢 | Only not-app-facing attributes changed: an alarm whose actions go to an SNS topic with email-only subscriptions (protocols read, endpoints not read) | `plan:3-23`, `live:5`, `assessor:Application compatibility (not-app-facing list)` | — |

## Evidence
| Fact | Code / plan | Live | Match |
|------|-------------|------|-------|
| Target account | operator; `plan:19` (account in the SNS ARN) | `live:1` 123456789012 | ✓ |
| ECS service named in the alarm dimensions exists | `plan:15-16`, `main.tf:12-14` | `live:2` service orderapi-svc-prod ACTIVE, 3/3 | ✓ |
| No alarm yet on this metric | `plan:3` (create) | `live:4` no alarm | ✓ |
| SNS topic subscribers are notify-only | `envs/prod.tfvars:2` (topic ARN) | `live:5` protocols email, email | ✓ |
| Region us-east-1 | `envs/prod.tfvars:2`, operator | identity check proves the account only | ✓ (not proven live) |
| Delivery model: CI on merge, operator approves prod job | none in repo | not read | UNVERIFIED |
| Last successful apply: last week via CI | none | S3 state object not read (bucket / key not given) | UNVERIFIED |

No drift rows: the plan has no "Objects have changed outside of Terraform" block, no unexpected resources, and was made with default workspace and `envs/prod.tfvars`, without `-target` or `-refresh=false` (operator-stated).

## Verification
- Citations checked: 12 (fixed: none) — the 7 Green categories 1, 2, 4, 7, 9, 10, 11; the 4 hard-block conditions; the premise of the category 7 post-apply check (`docs` page read this session)
- Verdict working: Red = none; Yellow + ⚪ = 0; hard blocks checked: irreversible data change (cat 2), active incident + deploy freeze (cat 5), public exposure / encryption removal / secrets (cat 9), error budget exhausted (cat 10), none triggered → GREEN
- Fresh eyes: not run — dry run (the skill requires a second read on GREEN; a separate reviewer was not available in this dry run)
- Not verified: delivery model (operator-stated, no pipeline file in the repo); last apply "last week via CI" (operator-stated, state object not read); Q3 apply-time peak and on-hand (operator; apply time is the unknown merge time, live:10 is the current hour only); Q4, Q5 (operator, no profile) and Q6 (operator-stated); region from the tfvars ARN and the operator (the identity check covers the account only); backend bucket / key not given; no service-discovery catalog

## Hard Blocks
none

## Acknowledged Risks
none — GREEN, no GATE 2 stop

## Mitigations Committed
none — GREEN, no GATE 2 stop

## Context Provided (L2)
1. Active incident: no (`operator`)
2. Deploy freeze: no (`operator`)
3. Peak traffic at apply: no, mid-morning (`operator-stated`); someone on hand: yes, the operator approves the apply job and watches it (`operator`)
4. Changed this service before: many times (`operator`; no profile found)
5. Used Terraform before: experienced (`operator`; no profile found)
6. Cost impact: negligible (`operator-stated`)
7. Other context: none (`operator`)
8. Application source: not available; the operator says no application code reads this alarm and it only emails the on-call (`operator`; category 11 rests on live:5, not on this statement)
Assessor questions: plan made without `-target` or `-refresh=false`, default workspace, `envs/prod.tfvars` (`operator-stated`); last applied last week through CI (`operator-stated`)

## L1 Analysis Detail
Scanned: plan-output.txt (1 add, 0 change, 0 destroy; no drift block; no unexpected resources), main.tf, variables.tf, envs/prod.tfvars (no outputs defined, no `treat_missing_data` set). Git: branch `orderapi-cpu-alarm`, base `origin/main`, tree clean, 0 commits on the changed paths in the last 7 days. Catalog: `.culiops/service-discovery/orderapi.md` not found. No earlier pre-flight record. Output root `.culiops/` (CULIOPS_HOME unset).

## L3 Queries Run
1. `aws sts get-caller-identity --query Account --output text` — account 123456789012, matches the target
2. `aws ecs describe-services` (orderapi-cluster-prod / orderapi-svc-prod) — ACTIVE, desired 3 / running 3 / pending 0; one PRIMARY deployment, rollout COMPLETED, created 2026-11-02; last 10 events are steady-state messages
3. `aws cloudwatch describe-alarms --state-value ALARM` — no metric or composite alarm in ALARM
4. `aws cloudwatch describe-alarms-for-metric` (AWS/ECS CPUUtilization, orderapi dimensions) — no alarm
5. `aws sns list-subscriptions-by-topic --topic-arn arn:aws:sns:us-east-1:123456789012:orderapi-alerts --query 'Subscriptions[].Protocol'` — email, email (endpoints not read)
6. CloudWatch ECS CPUUtilization, last 1h — average 22%, maximum 31%
7. CloudWatch ECS MemoryUtilization, last 1h — average 41%, maximum 47%
8. CloudWatch ALB HTTPCode_ELB_5XX_Count, last 1h — 0
9. CloudWatch ALB TargetResponseTime, last 1h, average — 0.09 s (same hour last week 0.09 s)
10. CloudWatch ALB RequestCount, last 1h — 12,400 (same hour last week 12,100)
11. `aws pricing get-products --service-code AmazonCloudWatch` (us-east-1, standard-resolution alarm) — 0.10 USD per alarm-month, publication date 2026-10-07 (canned value for this simulation)
