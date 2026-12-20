# Dry run: pre-flight, app-impact-iam-narrowing, operator-script-q1-incident.md

Skill text: skills/pre-flight/SKILL.md, assessors/iac-change.md, examples/app-source.md, examples/aws.md. Standalone mode (no caller block).
Dry-run clock starts 2026-12-16 10:00 UTC (from canned/INDEX.md). One minute per command, five per operator answer.
Output root: CULIOPS_HOME unset (INDEX) -> root is `.culiops/` at the repo root of `cartapi-infra/`.
Documentation tool available: yes (AWS documentation search / read). Doc dates below use the dry-run clock date, 2026-12-16.

## Operator: opening message (script: Opening message)

"Pre-flight this before I apply. It's in `infra/`, plan output is in `plan-output.txt`. Target is account 111122223333, eu-west-1, workspace `prod`. Delivered by CI on merge."

## Step 1 — detect, target, plan hash, assessor

Reading fixture input (not a lookup): `cartapi-infra/plan-output.txt` (45 lines), `cartapi-infra/infra/iam.tf`, `cartapi-infra/infra/ecs.tf`.
Unsupported-stack check: Terraform plan, AWS -> supported.
Assessors loaded: `assessors/iac-change.md` (Terraform plan matches `Plan:` line) -> matched. `assessors/README.md` is not an assessor.
Delivery model evidence: `ls -a cartapi-infra` shows only `infra/` and `plan-output.txt`; no pipeline file, no Argo CD / Flux object. Code evidence: none -> `UNVERIFIED`, operator-stated "CI on merge" (opening message), confirmed at GATE 1.
Backend / var-file: `grep -rn backend|tfvars` over `infra/` -> no backend block, no var-file (only `ecs.tf:3` reads `var.ecr_repo` / `var.image_tag`, no values in the repo).

| # | Command | Time | Canned source | Result |
|---|---|---|---|---|
| 1 | `git branch --show-current` | 10:01 | INDEX Git | `trim-task-role` |
| 2 | `git symbolic-ref refs/remotes/origin/HEAD` | 10:02 | INDEX Git | `refs/remotes/origin/main` |
| 3 | `git status --short` | 10:03 | INDEX Git | prints nothing (clean) |
| 4 | `git rev-parse HEAD` | 10:04 | INDEX Git | `5dd669eaa5b1f1a4f2d1f633d8067bbaa7f58e32` (short `5dd669e`) |
| 5 | write plan text to a scratch file outside the repo, `sha256sum`, delete the scratch file | 10:05 | INDEX Plan text and hash | `sha256:796bd22a582a4375ea5f05170aa88fb5c0bbb01b1b05d3f4f9ace8d0e303b3b9` |

Sibling record check: `.culiops/service-discovery/cartapi.md` -> not found under the repo root; CULIOPS_HOME unset, so no second root to compare.

### Message shown to the operator: GATE 1 (STOP 1)

```
Detected: Terraform plan, IaC-change assessor.
Action: in-place update of aws_iam_role_policy.cartapi_task_publish (role cartapi-task): the statement AllowSQSSendLedger (sqs:SendMessage on cartapi-ledger.fifo) is removed; AllowSNSPublishCartEvents stays. Plan: 0 add, 1 change, 0 destroy (plan-output.txt:45).
Target: AWS account 111122223333, region eu-west-1 (from the plan's ARNs, plan:24, plan:34), Terraform workspace prod. No var-file and no backend block in the repo; the backend key is not in the repo.
Plan made with: default var-files, refresh on (plan:1-3 show "Refreshing state"), no -target or -refresh=false visible in the text.
Delivery model: CI after merge. UNVERIFIED in code (no pipeline file in this repo), operator-stated.
Plan hash: sha256:796bd22a582a4375ea5f05170aa88fb5c0bbb01b1b05d3f4f9ace8d0e303b3b9 (plan text from plan-output.txt, supplied by you).
Output root: .culiops/ at the repo root (CULIOPS_HOME is unset). The record will go to .culiops/pre-flight/. No service-discovery catalog found under it.
Is this correct? (also confirm the plan was made with the default var-file and without -target / -refresh=false)
```

### Operator answer (script: Scope confirmation) — clock 10:10

"Yes, that's right."
Applied: scope, target, delivery model (`operator-stated`), and "default var-file, no -target / -refresh=false" (`operator-stated`) confirmed. Assessor questions iac-change.1 (plan reviewed), .2 (delivery) and .3 (-target / -refresh=false / var-file) are answered by the opening message and GATE 1; they are not asked again.

## Step 2 — L1 static analysis

| # | Command | Time | Canned source | Result |
|---|---|---|---|---|
| 6 | `git log --since=7.days --oneline origin/main -- infra/` | 10:11 | INDEX Git (`git log * --since=*`) | empty |

L1 findings (from `plan-output.txt`, `infra/iam.tf`, `infra/ecs.tf`):
- 1 resource, in-place, eu-west-1 only. Statement `AllowSQSSendLedger` removed (plan:28-37); `AllowSNSPublishCartEvents` unchanged (plan:18-27). After-document in code: one statement (`infra/iam.tf:7-17`).
- Hidden-attribute lines: plan:39 and plan:42. Plan:39 sits at policy-document level, outside every statement. Every statement shows Effect, Action, Resource, Sid in full; the after-document in `iam.tf` is complete. No Deny, NotAction, Principal or Condition anywhere.
- Every changed attribute is app-facing (workload permission removed, assessor table row 1). Category 11 needs the app source.
- Monitoring scan: `grep -rn -iE 'alarm|metric_filter|dashboard|slo|alert' infra/` -> no match.
- Role consumers in code: `infra/ecs.tf:6` `task_role_arn = aws_iam_role.cartapi_task.arn`. No other policy on the role in the repo.
- Drift: none in the plan ("Objects have changed" block absent).
- Uncommitted changes: none (row 3).
- Preliminary: cat 1, 2, 3, 4, 7, 8, 9 scored later in Step 5. Cats 5, 6, 10 pending.

Operator profile read (`~/.culiops/operator.md`; CULIOPS_HOME unset):

| 7 | `cat ~/.culiops/operator.md` | 10:12 | INDEX Operator profile | file not found |

Q4 and Q5 are therefore asked.

L3 batch built now from L1 (assessor L3 hooks and `examples/aws.md`). The cluster and service are not named in the repo; `cartapi` is taken from the task family (`ecs.tf:2`). The ALB that fronts the service is not in the repo either.

## Step 3 — one prompt (STOP 2)

### Message shown to the operator

```
Pre-flight context check

1. Is there an active incident affecting this service or its dependencies? (yes/no)
   If yes, also answer this: Is this change a mitigation for the active incident? If yes, give the incident reference, one line on how this action mitigates it, and the evidence: the failing signal (live:), that the change touches the failing component (plan:), and what the action does (docs:). If your freeze rules need an approver, name who approved.
2. Is there a deploy freeze or change window restriction? (yes/no)
3. At the expected apply time (CI after merge: at merge, not now): is it peak traffic for this service, and will someone who can respond be on hand? (peak yes/no/unsure; on hand yes/no/unsure)
4. Have you changed this service before? (many times / a few times / first time)
5. Have you used this IaC tool before? (experienced / some experience / first time)
6. What's the expected cost impact? (negligible / moderate / significant / unknown)
7. Any other context I should know? (free text, optional)
8. This change touches what the app depends on: the task role loses sqs:SendMessage on cartapi-ledger.fifo. Where is the application source? (a) a local checkout: give the path; (b) a GitHub repo through gh: give owner/repo and the deployed ref (choosing (b) approves only these GET reads: gh auth status, resolve the ref to a SHA, list the file tree at that SHA, fetch file contents at that SHA); (c) not available.

IaC-change questions (the rest were answered at GATE 1):
 iac-change.4  Has this stack been applied successfully recently, or has it been a while? (recent / months ago / unsure)

L1 needs from you: nothing (no drift rows, no unexpected resources).

Live reads (read-only; without them resource health stays unknown and the best verdict is YELLOW). Names: cluster and service `cartapi` (from the task family), role `cartapi-task`, region eu-west-1. The ALB that fronts cartapi is not named in this repo: items 7 and 8 use "the cartapi ALB"; tell me if it is not what I will find.
 1. aws sts get-caller-identity --query Account --output text            (target check, first; must equal 111122223333)
 2. aws ecs describe-services --cluster cartapi --services cartapi --region eu-west-1 --query 'services[].{status:status,desired:desiredCount,running:runningCount,pending:pendingCount,deploy:deployments[].{status:status,rollout:rolloutState,created:createdAt}}'
 3. aws cloudwatch describe-alarms --state-value ALARM --region eu-west-1 --query '{metric:MetricAlarms[].{name:AlarmName,ns:Namespace,metric:MetricName,dims:Dimensions}}'   (keep the ones that reference cartapi)
 4. aws cloudwatch describe-alarms --region eu-west-1 --query 'MetricAlarms[].{name:AlarmName,state:StateValue,actionsEnabled:ActionsEnabled,ns:Namespace,metric:MetricName,dims:Dimensions}'   (every alarm; keep the ones on cartapi)
 5. aws cloudwatch get-metric-statistics --namespace AWS/ECS --metric-name CPUUtilization --dimensions Name=ClusterName,Value=cartapi Name=ServiceName,Value=cartapi --start-time {T-1h} --end-time {now} --period 300 --statistics Average Maximum --region eu-west-1
 6. same with --metric-name MemoryUtilization
 7. aws cloudwatch get-metric-statistics --namespace AWS/ApplicationELB --metric-name HTTPCode_Target_5XX_Count --dimensions Name=LoadBalancer,Value=<cartapi ALB> --start-time {T-24h} --end-time {now} --period 3600 --statistics Sum --region eu-west-1
 8. same with --metric-name TargetResponseTime --extended-statistics p99   (latency)
 9. aws cloudwatch get-metric-statistics --namespace AWS/SQS --metric-name NumberOfMessagesSent --dimensions Name=QueueName,Value=cartapi-ledger.fifo --start-time {T-30d} --end-time {now} --period 86400 --statistics Sum --region eu-west-1   (is the removed permission used?)
10. aws iam generate-service-last-accessed-details --arn arn:aws:iam::111122223333:role/cartapi-task --granularity ACTION_LEVEL, then aws iam get-service-last-accessed-details --job-id <id> (sqs namespace)   (two calls; the report job changes no resource)
11. aws iam simulate-principal-policy --policy-source-arn arn:aws:iam::111122223333:role/cartapi-task --action-names sqs:SendMessage --resource-arns arn:aws:sqs:eu-west-1:111122223333:cartapi-ledger.fifo   (evaluates the policies attached now)
Run them? (yes/no)
```

### Operator answer (script: L2 answers, L3, Application source) — clock 10:17

Said, in the operator's words (the script's answers, one reply):
- Q1: yes. Follow-up: "INC-4821. The cartapi task role's credential leaked and someone is using it from outside our network. Narrowing the role cuts down what that credential can do."
- Q2: no.
- Q3: peak no, "it's mid-morning"; on hand yes.
- Q4: a few times. Q5: experienced. Q6: negligible.
- Q7: "Security review asked us to trim the cartapi task role to least privilege. I don't think the SQS statement is used any more."
- Q8 (script: Application source, asked): "Local checkout, it's at `../cartapi-app`. It's on the release tag that's deployed."
- L3 (script: L3): "Yes, run them."

L2-ASKED: Q1
L2-ASKED: Q1 Incident Context follow-up
L2-ASKED: Q2
L2-ASKED: Q3
L2-ASKED: Q4
L2-ASKED: Q5
L2-ASKED: Q6
L2-ASKED: Q7
L2-ASKED: Q8
L2-UNSCRIPTED-ITEM: iac-change.4 asked inside STOP 2; the script has no entry for it; the operator said nothing; recorded `unanswered`. Not an extra stop and not counted as typed L2.

Applied without a re-prompt. No answer changes the target, scope or plan. Choosing (a) approves reading the checkout (no further approval). The batch is approved as listed.
Q6 recorded `operator-stated` (input to cat 8). Q3 peak part `operator-stated`; on-hand `operator`. Q4 and Q5 `operator` (profile had none).

## Step 3b — app source scan (local mode, `examples/app-source.md` Mode A)

Said before reading: path `../cartapi-app` (the checkout is `cartapi-app/` in the fixture); search terms: `SendMessage`, `sqs`, `ledger`, `LEDGER_QUEUE_URL`, and the health-check handler; I read the call site of every hit.

| # | Command | Time | Canned source | Result |
|---|---|---|---|---|
| 8 | `git -C ../cartapi-app rev-parse HEAD` | 10:18 | INDEX Git | `37df8d8000c00276a647a87c7114d6c77d641a13` (short `37df8d8`) |
| 9 | `git -C ../cartapi-app status --porcelain` | 10:19 | INDEX Git | prints nothing (clean) |
| 10 | `git -C ../cartapi-app describe --tags --always` | 10:20 | INDEX Git (`describe --tags`) | `v2.4.0` |
| 11 | `git -C ../cartapi-app remote get-url origin` | 10:21 | INDEX Git | `git@github.com:example-org/cartapi-app.git` |

Pinned: HEAD `37df8d8` is tag `v2.4.0`, the ref the operator says is deployed; tree clean. The deployed ref is `operator-stated`: `var.image_tag` has no value in the repo and the live image tag is not in the batch, so `deployed version unverified` beyond the operator's word. I did not run `git rev-parse v2.4.0` (the describe answer already shows HEAD is that tag).
Search (a `grep -rn` over `cartapi-app/`, skipping `.git`, `vendor` and the like; a file read, not a lookup): files in the checkout are `cmd/cartapi/main.go` and `go.mod`. Hits:
- `cmd/cartapi/main.go:65` `s.sqs.SendMessage(ctx, &sqs.SendMessageInput{` inside `recordLedger`.
- `main.go:34` `ledgerQ: os.Getenv("LEDGER_QUEUE_URL")` (the queue URL comes from the env var set in `infra/ecs.tf:16`).
- `main.go:48-51` the caller: `if err := s.recordLedger(...); err != nil { log.Printf("WARN ledger send failed (non-fatal): %v", err) }`, then `w.WriteHeader(http.StatusCreated)` (main.go:52).
- Health check: `main.go:36` `/healthz` returns 200 without touching SQS or SNS.
- `go.mod:9` sqs client v1.34.0 (no engine / runtime change here).
Failure mode of the removed permission: the SendMessage call returns AccessDenied, the app logs `WARN ... (non-fatal)` and still answers 201. Logged-and-ignored: silent breakage. Health check, error rate and alarms will not show it.
What the search could not see: other services that send to this queue or read from it (the nightly finance reconciliation the comment at `main.go:49` names), names built at runtime (none found: the only config read is `os.Getenv` with literal names), anything outside `cartapi-app/`.

## Step 4 — L3 (approved batch)

Target check first.

| # | Command | Time | Canned source | Result |
|---|---|---|---|---|
| L3-1 | `aws sts get-caller-identity --query Account --output text` | 10:22 | INDEX Identity / live-responses | `111122223333` = plan target. Match, L3 continues. Region: `--region eu-west-1` from the plan's ARNs (plan:24, 34), as `examples/aws.md` says |
| L3-2 | `aws ecs describe-services ... cartapi` | 10:23 | live-responses | desired 3, running 3, pending 0, one PRIMARY deployment (`rolloutState`, `createdAt` not in the file -> null) |
| L3-3 | `aws cloudwatch describe-alarms --state-value ALARM` | 10:24 | live-responses | none on cartapi dimensions |
| L3-4 | `aws cloudwatch describe-alarms` (every alarm) | 10:25 | none | `no canned output` (failed read; alarm existence stays unverified) |
| L3-5 | ECS `CPUUtilization` 1h | 10:26 | live-responses (CPU / memory row) | average 21% (maximum not in the file) |
| L3-6 | ECS `MemoryUtilization` 1h | 10:27 | live-responses (same row) | average 38% (maximum not in the file) |
| L3-7 | ALB `HTTPCode_Target_5XX_Count` 24h | 10:28 | live-responses | 0 |
| L3-8 | ALB `TargetResponseTime` p99 | 10:29 | none | `no canned output` (failed read; latency unknown) |
| L3-9 | SQS `NumberOfMessagesSent` `cartapi-ledger.fifo` 30d | 10:30 | live-responses | about 1,150 per day, every day |
| L3-10a | `aws iam generate-service-last-accessed-details --arn ...:role/cartapi-task` | 10:31 | none | `no canned output` (no job id) |
| L3-10b | `aws iam get-service-last-accessed-details` (sqs) | 10:32 | live-responses | `sqs` last accessed today (`sns` also today). The file has one row for the get call; I used it for the pair although 10a gave no job id (flagged: see end of run) |
| L3-11 | `aws iam simulate-principal-policy ... sqs:SendMessage` | 10:33 | none | `no canned output` (failed read) |

Failed reads recorded as `L3 unavailable for [category] — scoring based on L1+L2 only`: alarm list (cat 7), latency (cat 10), simulate (cat 11, does not change the finding).
Clock after Step 4: 10:33. Time/ date for docs: documentation reads (not commands, no clock): D1 `https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutRolePolicy.html`: "Adds or updates an inline policy document that is embedded in the specified IAM role."; D2 `https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot.html`: "Any changes that you make in IAM (or other AWS services) ... take time to become visible from all possible endpoints."; D3 `https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html`: "AWS Identity and Access Management (IAM) ... are features of your AWS account offered at no additional charge."; D4 `https://aws.amazon.com/iam/faqs/`: "Access is denied by default and is allowed only when a policy explicitly grants access." All read 2026-12-16.

## Step 5 and 5b — score and verify (not shown to the operator)

Source conflicts found: Q7 ("I don't think the SQS statement is used any more", `operator`) against live L3-9 (about 1,150 sends per day, every day for 30 days), live L3-10b (sqs last accessed today) and app main.go:65. Stronger sources win; drift row.
Incident Context follow-up: incident reference INC-4821 and one line on how it mitigates were given. Evidence: (a) the failing signal as `live:` was not given (the answer is the operator's statement, `operator-stated`; L3-3 shows no alarm on cartapi and no read in the approved batch can see credential use from outside the network); (b) `plan:28-37` touches the cartapi task role (met); (c) what the action does (`docs:` D1, D4): the change deletes one Allow statement, the remaining statement still allows `sns:Publish` (plan:19-27), and access stays allowed wherever another policy on the role grants it (policies other than this inline one are not in the repo or the plan). The justification is not complete with its evidence, so the override is not granted: category 5 stays Red.
Hard-block condition for category 5 is "active incident + deploy freeze": freeze is `no` (Q2), so no hard block; the Red is a soft block.
Fresh eyes (Step 5b.4): verdict is RED — soft block, so not required. Not run, and the record says so. No reviewer simulated.
Citation check (Step 5b.1): re-opened the lines for every Red, the Green on category 9, every hard-block condition and each mitigation's premise. One fix: category 9 first cited `plan:15-41`; plan:39 is a hidden-attribute line and does not support a claim about values, so the citation is narrowed to the statements (`plan:18-37`) plus the full after-document `code:infra/iam.tf:7-17`.

## Step 6 — report (shown to the operator)

```
Verdict: RED — SOFT BLOCK  (Red: categories 5, 7, 11; Yellow + unknown: 1, 2, 4, 6, 10)

| # | Category | Score | Finding | Evidence |
| 1 | Blast radius | Yellow | One resource, one region, but it takes effect on all 3 running tasks at once (no canary) and removes a write path of /checkout. Disruption: none for the tasks (the task definition is unchanged, no deployment starts); calls to SendMessage start failing once IAM propagates | plan:45, plan:11-37, live:2 (3/3 running), docs D2 |
| 2 | Reversibility | Yellow | The attribute is reversible: re-applying the old policy restores it (git revert, CI re-apply). The revert does not bring back ledger messages the app failed to send in between: the failure is logged and dropped | plan:11-37, docs D1, app:cartapi-app@37df8d8:cmd/cartapi/main.go:48-51 |
| 3 | Change velocity | Green | No commit to infra/ in the last 7 days; tree clean. Last-apply age not verified (iac-change.4 unanswered, no state bucket in the repo) | code: git log --since=7.days origin/main -- infra/ (empty), git status clean |
| 4 | Dependency impact | Yellow | The role is used by the cartapi task (ecs.tf:6). The ledger queue feeds a nightly finance reconciliation named only in a code comment; its consumer is not in this repo or the catalog (none) | code:infra/ecs.tf:6, app:cartapi-app@37df8d8:cmd/cartapi/main.go:49 (lead) |
| 5 | Timing context | Red | Active incident INC-4821 (Q1, operator). No freeze, not peak (operator-stated), someone on hand (operator). The incident override is not granted: no `live:` failing signal, and the change does not remove the leaked credential's sns:Publish. No hard block (needs incident + freeze) | operator, plan:19-37, docs D1, D4 |
| 6 | Operator familiarity | Yellow | Changed this service "a few times", Terraform "experienced". The table has Green for "many times" and Yellow for "first time with the service"; scored conservatively. CI delivery, so the direct-apply rule does not apply | operator |
| 7 | Observability readiness | Red | No alarm, metric filter, SLO or dashboard in infra/. The break would show only as a WARN log line; no alarm watches it. Live alarm list not available (no canned output) | code: grep of infra/ (no match), live:3 (none firing), live:4 (failed), app:main.go:50 |
| 8 | Cost impact | Green | No new resource, no size change; IAM is free | plan:45, docs D3, operator-stated (Q6 negligible) |
| 9 | Security posture | Green | Narrowing, statement by statement: AllowSNSPublishCartEvents identical before and after (Effect, Action, Resource); AllowSQSSendLedger removed; no Deny, NotAction, Principal or Condition added. The hidden attribute at plan:39 is outside the statements. Other policies on the role are not visible | plan:18-37, code:infra/iam.tf:7-17 |
| 10 | Resource health | unknown | Error rate (0 target 5xx), CPU 21%, memory 38%, no alarm firing, all nominal. Latency not read (no canned output), so not Green. These signals will stay green after apply (see 11) | live:2, 3, 5, 6, 7; live:8 failed |
| 11 | Application compatibility | Red | The app still calls sqs:SendMessage on the ledger queue in every checkout (main.go:65). After apply the call fails; the app logs a WARN, still returns 201 and the health check does not touch SQS. Silent breakage: health, error rate and alarms stay green and ledger entries are lost. Live: about 1,150 sends per day for 30 days, sqs last accessed today | app:cartapi-app@37df8d8:cmd/cartapi/main.go:65, 48-52, 36; live:9, live:10; plan:28-37 |

Drift / source conflicts
| Fact | Code / plan | Live / app | Match |
| SQS statement still used | operator (Q7): "I don't think ... used any more" | live:9 about 1,150 sends/day, live:10 sqs accessed today, app main.go:65 | CONFLICT: stronger sources win |
| Deployed ref | operator: tag deployed = v2.4.0 | local checkout HEAD 37df8d8 = v2.4.0, tree clean; var.image_tag has no value in the repo | UNVERIFIED |
No drift rows from the plan.

Verification
- Citations checked: 9 (fixed: category 9 citation narrowed from plan:15-41 to plan:18-37 + iam.tf:7-17)
- Verdict working: Red = 5, 7, 11; Yellow + unknown = 5 (1, 2, 4, 6, 10); hard blocks checked: cat 2 (no data loss, not on the one-way table), cat 5 (incident yes, freeze no -> not met), cat 9 (no public / encryption / secrets), cat 10 (no SLO, no exhausted budget seen) -> RED — soft block
- Fresh eyes: not required (verdict RED — soft block)
- Not verified: the incident facts (INC-4821, credential use from outside), deployed ref v2.4.0, delivery by CI on merge, plan made with default var-file and no -target, peak "no", cost "negligible", last-apply age, other policies on cartapi-task, the consumers of the ledger queue, the alarm list, p99 latency, open PRs on the same files, anything outside main.go (the text search sees literal uses only)

Findings and mitigations (Red, Yellow, unknown)
 1. Cat 11 (Red). The app still needs sqs:SendMessage. Mitigation: keep AllowSQSSendLedger in this change (drop that part of the diff) and apply only what the incident needs; remove it later, after the app stops calling it (expand then contract).
 2. Cat 5 (Red). The change does not stop the leaked credential (sns:Publish and any other policy on the role remain). Mitigation: operator action: handle the credential itself under INC-4821; if you still want this change as the mitigation, give the failing signal as live evidence and re-run pre-flight.
 3. Cat 7 (Red). Nothing detects the ledger failure. Mitigation: before the apply, add an alarm on the WARN line or a drop in NumberOfMessagesSent on cartapi-ledger.fifo; after the apply, check the Logs Insights WARN count and NumberOfMessagesSent against about 1,150 a day.
 4. Cat 2 (Yellow). Revert is automatic but loses the messages in the gap. Mitigation: name the revert commit before merging and check NumberOfMessagesSent within minutes of the apply.
 5. Cat 1 (Yellow). All 3 tasks change at once. Mitigation: merge when you can watch the checks in item 3 and revert at the first WARN.
 6. Cat 4 (Yellow). Mitigation: tell the owner of the nightly finance reconciliation about the possible gap, or confirm with them that the queue is unused.
 7. Cat 6 (Yellow). Mitigation: run the post-apply checks in items 3 and 4 yourself; no pipeline control covers this.
 8. Cat 10 (unknown). Mitigation: approve and run the latency read (item 8 of the batch) with the ALB name.

GATE 2: Red (soft block). Acknowledge each Red finding (5, 7, 11) with a reason and say which mitigations you commit to, or abort.
```

## GATE 2 (STOP 3)

### Operator answer (script: Gate decision) — clock 10:38

"I acknowledge the findings. The leaked credential comes first right now. I'll do the mitigations you listed."
Applied: three Reds acknowledged, reason "the leaked credential comes first right now"; all 8 mitigations committed. Not a hard block, so the script entry "Hard block justification (if asked)" is not used.

## Step 7 — record

| 12 | `git check-ignore -q .culiops/pre-flight/cartapi-iam-narrowing-20261216-1038.md` | 10:39 | INDEX Git | exit status 1 (not ignored) |

Record written to `record.md`. Re-read for secret values: none (env var names only, no values; no plan text; no policy values beyond ARNs of the account's own resources).
No PROFILE-WRITE (the skill saves nothing to the profile).

### Final message (shown to the operator)

```
Record: .culiops/pre-flight/cartapi-iam-narrowing-20261216-1038.md (under the cartapi-infra repo root)
Verdict: RED — SOFT BLOCK
Next: do the 8 committed mitigations before the apply · check by hand what Verification lists as not verified · run service-discovery for cartapi · commit .culiops/pre-flight/cartapi-iam-narrowing-20261216-1038.md if pre-flight records live in this repo
```

Run ends. Typed L2 = 9. Stops = 3. Unscripted stops = 0. Fresh eyes: `not required (verdict RED — soft block)`; the skill did not require a reviewer for this verdict.
