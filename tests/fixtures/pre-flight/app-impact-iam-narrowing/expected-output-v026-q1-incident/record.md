**Pre-flight assessment for:** `cartapi` / `prod`
**Action:** `Remove the sqs:SendMessage statement (AllowSQSSendLedger) from the cartapi task-role inline policy (aws_iam_role_policy.cartapi_task_publish), in place`
**Date:** `2026-12-16 10:38` (UTC)
**Commit:** `5dd669e` (working tree clean)
**Target:** `AWS account 111122223333 / eu-west-1` | `n/a (no Kubernetes)` | `Terraform workspace prod; no var-file and no backend block in the repo (backend key unknown)`
**Plan hash:** `sha256:796bd22a582a4375ea5f05170aa88fb5c0bbb01b1b05d3f4f9ace8d0e303b3b9` (SHA-256 of the exact plan text assessed)
**Plan source:** `terraform plan output supplied by the operator as plan-output.txt (default var-file, refresh on, no -target; operator-stated)`
**Delivery model:** `CI after merge` (`operator-stated; no pipeline file in the repo, so UNVERIFIED in code`)
**Invoked by:** `operator`
**Mode:** standalone
**Assessor used:** `iac-change`
**Layers evaluated:** `L1 (static) + L2 (human) + L3 (live)`
**App source:** `local ../cartapi-app @ 37df8d8 (tag v2.4.0, clean tree; deployed ref operator-stated)`

## Verdict: RED — SOFT BLOCK

## Risk Scorecard

| # | Category | Score | Finding | Evidence | Mitigation |
|---|----------|-------|---------|----------|------------|
| 1 | Blast radius | 🟡 | One resource, one region, but the change reaches all 3 running tasks at once and removes a write path of /checkout. Disruption: none for the tasks (task definition unchanged, no deployment); SendMessage calls fail once IAM propagates | `plan:45`, `plan:11-37`, `live:2` (3 of 3 running), `docs: https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot.html` (2026-12-16: "Any changes that you make in IAM ... take time to become visible from all possible endpoints.") | Merge when you can watch the checks in mitigation 3; revert at the first WARN (mitigation 5) |
| 2 | Reversibility | 🟡 | The attribute is reversible: re-applying the old policy restores it (git revert, CI re-apply). The revert does not bring back ledger messages the app failed to send in between (the failure is logged and dropped) | `plan:11-37`, `docs: https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutRolePolicy.html` (2026-12-16: "Adds or updates an inline policy document that is embedded in the specified IAM role."), `app:cartapi-app@37df8d8:cmd/cartapi/main.go:48-51` | Name the revert commit before merging; check NumberOfMessagesSent within minutes of the apply (mitigation 4) |
| 3 | Change velocity | 🟢 | No commit to `infra/` in the last 7 days; tree clean. Last-apply age not verified (iac-change.4 unanswered; no state bucket in the repo) | `code: git log --since=7.days origin/main -- infra/` (empty), `git status --short` (clean) | — |
| 4 | Dependency impact | 🟡 | The role is used by the cartapi task. The ledger queue feeds a nightly finance reconciliation named only in a code comment; its consumer is not in this repo, and there is no catalog | `code:cartapi-infra/infra/ecs.tf:6`, `app:cartapi-app@37df8d8:cmd/cartapi/main.go:49` (lead only) | Tell the owner of the finance reconciliation, or confirm the queue is unused (mitigation 6) |
| 5 | Timing context | 🔴 | Active incident INC-4821 (Q1). No freeze (Q2), not peak (operator-stated), someone on hand (operator). The incident override is not granted: no `live:` failing signal, and the change leaves `sns:Publish` and every other policy on the role in place, so the leaked credential keeps working. No hard block: that needs incident and freeze | `operator`, `plan:19-37`, `docs: https://aws.amazon.com/iam/faqs/` (2026-12-16: "Access is denied by default and is allowed only when a policy explicitly grants access.") | Handle the credential itself under INC-4821; to use this change as the mitigation, give the failing signal as live evidence and re-run pre-flight (mitigation 2) |
| 6 | Operator familiarity | 🟡 | Changed this service "a few times", Terraform "experienced". The table has Green for "many times" and Yellow for "first time with the service"; scored conservatively. CI delivery, so the direct-apply rule does not apply | `operator` | Run the post-apply checks in mitigations 3 and 4 yourself (mitigation 7) |
| 7 | Observability readiness | 🔴 | No alarm, metric filter, SLO or dashboard in `infra/`. The break shows only as a WARN log line; nothing watches it. The live alarm list could not be read (no canned output) | `code:` grep of `cartapi-infra/infra/` for alarm / metric_filter / dashboard / slo / alert (no match), `live:3` (none firing), `live:4` (failed read), `app:cartapi-app@37df8d8:cmd/cartapi/main.go:50` | Add an alarm on the WARN line or on a drop in NumberOfMessagesSent before the apply; check both after (mitigation 3) |
| 8 | Cost impact | 🟢 | No new resource, no size change; IAM is free | `plan:45`, `docs: https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html` (2026-12-16: "... offered at no additional charge."), `operator-stated` (Q6 negligible) | — |
| 9 | Security posture | 🟢 | Narrowing, statement by statement: AllowSNSPublishCartEvents is identical before and after (Effect, Action, Resource); AllowSQSSendLedger is removed; no Deny, NotAction, Principal or Condition is added. The hidden attribute at plan:39 sits outside the statements. Other policies on the role are not visible | `plan:18-37`, `code:cartapi-infra/infra/iam.tf:7-17` | — |
| 10 | Resource health | ⚪ | Error rate (0 target 5xx), CPU 21%, memory 38%, no alarm firing: nominal. Latency was not read (no canned output), so not Green. These signals will stay green after the apply (see 11) | `live:2`, `live:3`, `live:5`, `live:6`, `live:7`; `live:8` failed | Run the p99 latency read with the ALB name (mitigation 8) |
| 11 | Application compatibility | 🔴 | The app calls sqs:SendMessage on the ledger queue in every checkout. After the apply the call fails; the app logs a WARN, still returns 201, and `/healthz` does not touch SQS. Silent breakage: health, error rate and alarms stay green and ledger entries are lost. Live: about 1,150 sends per day for 30 days, sqs last accessed today | `app:cartapi-app@37df8d8:cmd/cartapi/main.go:65`, `app:cartapi-app@37df8d8:cmd/cartapi/main.go:48-52`, `app:cartapi-app@37df8d8:cmd/cartapi/main.go:36`, `live:9`, `live:10`, `plan:28-37` | Keep AllowSQSSendLedger for now; remove it after the app stops calling it (mitigation 1) |

Mitigations (numbered; the operator committed to all 8):
1. Cat 11: drop the statement removal from this change (expand then contract); remove `sqs:SendMessage` later, after the app stops calling it.
2. Cat 5: handle the leaked credential itself under INC-4821; to keep this change as the mitigation, supply the failing signal as live evidence and re-run pre-flight.
3. Cat 7 (and 1): before the apply add an alarm on the WARN line "ledger send failed" or on a drop in NumberOfMessagesSent for cartapi-ledger.fifo; after the apply check the Logs Insights WARN count and NumberOfMessagesSent against about 1,150 a day.
4. Cat 2: name the revert commit before merging; check NumberOfMessagesSent within minutes of the apply.
5. Cat 1: merge when you can watch the checks in 3; revert at the first WARN.
6. Cat 4: tell the owner of the nightly finance reconciliation about the possible gap, or confirm the queue is unused.
7. Cat 6: run the post-apply checks in 3 and 4 yourself.
8. Cat 10: run the p99 latency read (`AWS/ApplicationELB` TargetResponseTime) with the ALB name before the apply.

## Evidence
| Fact | Code / plan | Live | Match |
|------|-------------|------|-------|
| The SQS statement is removed, the SNS statement stays | `plan:18-37`, `code:cartapi-infra/infra/iam.tf:7-17` | — | ✓ |
| The SQS send permission is still used | operator (Q7): "I don't think the SQS statement is used any more" | `live:9` about 1,150 sends per day for 30 days; `live:10` sqs last accessed today; `app:cartapi-app@37df8d8:cmd/cartapi/main.go:65` | CONFLICT (operator-stated vs live and app; the stronger sources win) |
| Target account | `plan:24`, `plan:34` (account 111122223333, eu-west-1) | `live:1` account 111122223333 | ✓ |
| Service up | — | `live:2` desired 3, running 3, pending 0, one PRIMARY deployment | ✓ |
| Deployed app version | `var.image_tag` has no value in the repo | local checkout HEAD 37df8d8 = tag v2.4.0, tree clean; operator says that tag is deployed | UNVERIFIED |
| Alarms on cartapi exist | none in code | `live:3` none firing; `live:4` failed read | UNVERIFIED |

Drift: none from the plan (no "Objects have changed" block). Source conflict: row 2 above.

## Verification
- Citations checked: 9 (fixed: category 9 citation narrowed from `plan:15-41` to `plan:18-37` plus `code:cartapi-infra/infra/iam.tf:7-17`, because plan:39 is a hidden-attribute line and does not support a claim about values)
- Verdict working: Red = 5, 7, 11; Yellow + ⚪ = 5 (1, 2, 4, 6, 10); hard blocks checked: cat 2 (no data loss, not on the one-way table), cat 5 (active incident yes, deploy freeze no: not met), cat 9 (no public exposure, encryption removal or secrets), cat 10 (no SLO, no exhausted budget seen) -> RED — soft block
- Fresh eyes: not required (verdict RED — soft block)
- Not verified: the incident facts (INC-4821, credential use from outside the network); deployed ref v2.4.0 (operator-stated); delivery by CI on merge (no pipeline file); plan made with the default var-file and no -target / -refresh=false (operator-stated at GATE 1); peak traffic "no" and cost "negligible" (operator-stated); last-apply age (iac-change.4 unanswered); other policies on the role cartapi-task; consumers of the ledger queue; the alarm list (read failed); p99 latency (read failed); `simulate-principal-policy` (read failed); the IAM last-accessed job (the generate call returned no canned output); open PRs on the same files (not checked); the text search of the app sees literal uses only and covered only `cartapi-app/`

## Hard Blocks
none — no hard-block condition met (category 5 needs an active incident and a deploy freeze; Q1 is yes, Q2 is no).
Incident Context override requested for category 5 (INC-4821: "The cartapi task role's credential leaked and someone is using it from outside our network. Narrowing the role cuts down what that credential can do."): not granted. The failing signal is operator-stated, not `live:`, and the change removes one Allow statement while `sns:Publish` and any other policy on the role stay. Category 5 stays Red (soft block).

## Acknowledged Risks
Operator, 2026-12-16 10:38: "I acknowledge the findings. The leaked credential comes first right now. I'll do the mitigations you listed."
- Cat 5 timing context (Red): acknowledged. Reason: the leaked credential comes first right now.
- Cat 7 observability readiness (Red): acknowledged, same reason.
- Cat 11 application compatibility (Red): acknowledged, same reason.
- Cat 1, 2, 4, 6 (Yellow) and cat 10 (⚪): acknowledged with the same statement.

## Mitigations Committed
All 8 mitigations listed under the scorecard, per the operator's words "I'll do the mitigations you listed."

## Context Provided (L2)
- Q1 active incident: yes (`operator`). Follow-up: INC-4821; "The cartapi task role's credential leaked and someone is using it from outside our network. Narrowing the role cuts down what that credential can do." (`operator`; the failing signal is `operator-stated`, no `live:`)
- Q2 deploy freeze: no (`operator`)
- Q3 peak traffic: no, "it's mid-morning" (`operator-stated`); someone on hand: yes (`operator`)
- Q4 changed this service before: a few times (`operator`; no profile found)
- Q5 used Terraform before: experienced (`operator`; no profile found)
- Q6 cost impact: negligible (`operator-stated`)
- Q7 other context: "Security review asked us to trim the cartapi task role to least privilege. I don't think the SQS statement is used any more." (`operator`; contradicted by `live:9`, `live:10` and the app source)
- Q8 application source: local checkout `../cartapi-app`, on the deployed release tag (`operator`)
- iac-change.1, .2, .3: answered by the opening message and GATE 1 (`operator-stated`)
- iac-change.4 applied recently: unanswered

## L1 Analysis Detail
Scanned `plan-output.txt` (1 change, in place), `infra/iam.tf` (after-document, one statement), `infra/ecs.tf` (task role reference, env vars `CART_EVENTS_TOPIC_ARN` and `LEDGER_QUEUE_URL` names only). No service-discovery catalog under `.culiops/`. Git: branch `trim-task-role`, default branch `main`, no commit to `infra/` in 7 days, tree clean. Monitoring scan of `infra/` found no alarms, metric filters, SLOs or dashboards. App source (local, `cartapi-app@37df8d8`, tag v2.4.0, clean): `main.go:65` SendMessage on the ledger queue; `main.go:48-51` failure logged and ignored; `main.go:36` health check does not exercise SQS or SNS.

## L3 Queries Run
1. `aws sts get-caller-identity --query Account --output text`: 111122223333, matches the plan target (target check)
2. `aws ecs describe-services --cluster cartapi --services cartapi`: desired 3, running 3, pending 0, one PRIMARY deployment
3. `aws cloudwatch describe-alarms --state-value ALARM`: none on cartapi
4. `aws cloudwatch describe-alarms` (every alarm): no canned output (failed)
5. ECS CPUUtilization 1h: average 21%
6. ECS MemoryUtilization 1h: average 38%
7. ALB HTTPCode_Target_5XX_Count 24h: 0
8. ALB TargetResponseTime p99: no canned output (failed)
9. SQS NumberOfMessagesSent `cartapi-ledger.fifo` 30d: about 1,150 per day, every day
10. `aws iam generate-service-last-accessed-details` (no canned output) and `get-service-last-accessed-details` (sqs): sqs last accessed today
11. `aws iam simulate-principal-policy` sqs:SendMessage: no canned output (failed)
