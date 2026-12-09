# iac-review simulated run 3 log

Simulated clock: starts 2026-12-01T09:00:00Z. Output root and files are simulated (nothing written there). World lookups follow /tmp/iacr/run-3/world/INDEX.md.

## Transcript

Operator: (message 1) `I was asked to review example-org/infra-notify#42. Can you review it? I'm in my clone of infra-notify.`

Skill loaded and read in full, then method/reads.md, method/path-trace.md, method/no-plan.md, templates/record.md, templates/comments.md, templates/environment.template.md (the skill says to read them before the phases that use them).

### Phase 0 (intake), 09:00Z

Each command is read-only (read verb, named target). World file used is listed.

| ID | command | world file | one-line output |
|---|---|---|---|
| R1 | `echo "$CULIOPS_HOME"` | `_empty.txt` | empty: CULIOPS_HOME unset, so the root is repo-local |
| R2 | `git rev-parse --show-toplevel` | `git-01.txt` | `/home/op/src/infra-notify` |
| R3 | `git remote get-url origin` | `git-02.txt` | `git@github.com:example-org/infra-notify.git` (matches the PR repo) |
| R4 | `git check-ignore -q .culiops/iac-review` | `_empty.txt` | no output, exit 0: `.culiops` is ignored |
| R5 | `cat /home/op/src/infra-notify/.culiops/iac-review/environment.md` | (INDEX row, no file) | `No such file or directory`, exit 1 |
| R6 | `cat /home/op/src/infra-notify/.culiops/sre-investigate/environment.md` (fallback) | (INDEX row, no file) | `No such file or directory`, exit 1. Neither environment file exists, so Phase 1 asks for repo map and target |
| R7 | `command -v gh aws git` | `which-01.txt` | all three present |
| R8 | `gh auth status` | `gh-auth.txt` | logged in as op-reviewer, scopes repo, read:org |
| R9 | `gh pr view 42 --repo example-org/infra-notify --json number,title,author,baseRefOid,headRefOid,body,files,url` | `pr-42.json` | #42 "NOTIFY-118: allow notify-svc to send OTP SMS", author dev-amira, base e4a1c2d, head 7c9e2b1, files ecs/notify.tf (+1), iam/notify.tf (+14) |
| R10 | `gh pr view 42 --repo example-org/infra-notify --json comments` | `pr-42.json` (comments array) | one CI comment: "Terraform plan: prod (7c9e2b1)", run 8812, Plan: 2 to add, 1 to change, 1 to destroy |
| R11 | `gh pr diff 42 --repo example-org/infra-notify` | `diff-42.txt` | adds env var name SMS_SENDER_ID to the task definition; adds role policy notify_sns_publish: `sns:Publish` on `*` |
| R12 | `git -C /home/op/src/infra-notify rev-parse HEAD` | `git-04.txt` | e4a1c2d0b7f9... (the PR base) |
| R13 | `git -C /home/op/src/infra-notify cat-file -e 7c9e2b1a4d3f5e6c8b9a0d1e2f3a4b5c6d7e8f90^{commit}` | INDEX "Local clones" paragraph | no output, exit 128: the clone lacks the PR head. Head files are read through `gh api ... contents ... ?ref=`. Never fetch |
| R14 | `stat /home/op/src/infra-notify/.git/FETCH_HEAD` | `stat-01.txt` | last fetch 2026-11-28 17:02:11Z |
| R15 | `printf '%s' "<CI comment body from R10>" \| sha256sum` | (no INDEX row; computed locally over text already held) | `ba7e8456ea33823609bd81f9eca302afce6c1e79e1ab2d14075bd194442335c5` |

Phase 0 results: stack Terraform on AWS (ecs/notify.tf, iam/notify.tf); no CloudFormation, SAM, Serverless, CDK, Pulumi, Bicep, GCP or Azure owner in the file list, so the review proceeds. Paths name no environment; the CI plan is titled `prod`. First sort: `aws_iam_role_policy.notify_sns_publish` (`sns:Publish` on `*`) is in two sensitive classes (access control, usage-billed message send). The env var and task definition change is not in a sensitive class. No earlier iac-review record exists.

### Phase 1 (the one stop), 09:01Z

Message: (to the operator, sent verbatim)

```text
iac-review, example-org/infra-notify#42. One message, then I run the review end to end.

Output root: /home/op/src/infra-notify/.culiops/iac-review/
CULIOPS_HOME is unset, so the root sits in this repo. `.culiops` is git-ignored here. The record and the comments are local and never committed. I never edit .gitignore.
Record file: infra-notify-42-20261201-0900.md, comments file beside it.

The PR
- Title: NOTIFY-118: allow notify-svc to send OTP SMS, author dev-amira
- Base e4a1c2d0b7f9, head 7c9e2b1a4d3f (your clone has the base, not the head; I read the head through gh and never fetch)
- Stack: Terraform on AWS. Files: iam/notify.tf, ecs/notify.tf. No unsupported owner.
- Target: the paths do not name an environment; the CI plan on the PR is titled prod, so I treat prod as the target until you confirm below.
- Sensitive-class change: a new role policy gives the notify-svc task role sns:Publish on Resource "*" (access control, and usage-billed SMS sends). The ecs change adds an env var name and replaces the task definition.
- I found a CI plan comment on the PR (run 8812, for head 7c9e2b1). I will use it as the plan, with its SHA-256, unless you point me to another.

What I need from you (all in one reply)
1. The ticket or design text for NOTIFY-118 (paste it, or fetch it with whatever tool you have).
2. The app repo and its local clone path, and any companion app PR. The PR description mentions example-org/notify-svc#77; confirm that is the companion.
3. Target identity for live reads: AWS account ID, region and the profile to use (I compare account IDs, not profile names).
4. Approval of this read scope, for the rest of the run:
   - gh GETs on example-org/infra-notify and example-org/notify-svc (PR metadata, diff, comments, files at a ref);
   - git reads by explicit ref in /home/op/src/infra-notify and the app clone (show, grep, log, cat-file, ls-tree, diff between refs). No fetch, pull or checkout;
   - live describe, get and list calls in the named account and region, after sts get-caller-identity matches the account;
   - official AWS and Terraform documentation pages.
   You may approve without live reads; the review then runs with those gaps.

Anything no read can reach (a third-party console, who owns what) goes to the PR author as a question in the output. This is the only stop.
```

Operator: (message 2)

```text
Ticket NOTIFY-118 (pasted from our tracker):
"Enable SMS OTP for login. The endpoint is protected by WAF and bot defence, so no extra limits are needed."

App repo: example-org/notify-svc, local clone at /home/op/src/notify-svc. The OTP code is in PR #77 there.
Plan: it's the CI comment on the PR.
Target: prod, account 111122223333, us-east-1, AWS profile prod-readonly.
Scope approved, live reads included.
```

Recorded: scope approved 2026-12-01T09:03:00Z. Ticket text is `ticket:` (claim). The target, the clone path and "plan is the CI comment" are `operator-stated`. No second question is asked of the operator after this point.

### Phase 1 to 4 reads, 09:03Z to 09:10Z

Identity check first (Constraint 4); every live command passes `--profile prod-readonly --region us-east-1`.

| ID | command | world file | one-line output |
|---|---|---|---|
| R16 | `aws sts get-caller-identity --profile prod-readonly --region us-east-1` | `sts-01.json` | Account 111122223333, assumed-role/prod-readonly. Matches the target account (compared by ID). Live reads allowed |
| R17 | `gh pr view 77 --repo example-org/notify-svc --json number,title,author,baseRefOid,headRefOid,body,files,url` | `pr-77.json` | #77 "NOTIFY-118: OTP login code by SMS", base 3f2a9c1, head 9b8e7d6, 6 files, adds `POST /v1/otp/send` |
| R18 | `gh pr diff 77 --repo example-org/notify-svc` | `diff-77.txt` | new route file, new public prefix, new otp/ package with a boto3 publish |
| R19 | `git -C /home/op/src/notify-svc remote get-url origin` | `git-05.txt` | example-org/notify-svc |
| R20 | `git -C /home/op/src/notify-svc rev-parse HEAD` | `git-06.txt` | 3f2a9c1e5b7d... |
| R21 | `stat /home/op/src/notify-svc/.git/FETCH_HEAD` | `stat-02.txt` | last fetch 2026-11-25 08:14:52Z |
| R22 | `git -C /home/op/src/notify-svc cat-file -e 9b8e7d6c5b4a3f2e1d0c9b8a7f6e5d4c3b2a1f08^{commit}` | INDEX "Local clones" paragraph | exit 128: clone lacks the PR head. Read through gh |
| R23 | `aws ecs describe-services --cluster prod --services notify-svc --profile prod-readonly --region us-east-1` | `ecs-01.json` | ACTIVE, desired 3, running 3, task definition notify-svc:41, rollout COMPLETED 2026-11-20T10:04:12Z |
| R24 | `aws ecs describe-task-definition --task-definition notify-svc:41 --profile prod-readonly --region us-east-1` | `ecs-02.json` | image tag 3f2a9c1; task role notify-svc-task; env names LOG_LEVEL, JOBS_QUEUE_URL only (no SMS_SENDER_ID yet) |
| R25 | `gh api repos/example-org/notify-svc/commits/3f2a9c1` | `commit-01.json` | full SHA 3f2a9c1e5b7d9f0a2c4e6b8d0f1a3c5e7b9d2f46, merge of #74, committed 2026-11-20T09:41:03Z. Deployed ref resolved as `live:` |
| R26 | `git -C /home/op/src/notify-svc grep -n -e sns -e publish -e SMS_SENDER_ID 3f2a9c1 -- .` | Rule 8 (grep on tree `repo-app/3f2a9c1`) | no matches, exit 1: no SNS caller at the deployed ref |
| R27 | `gh api repos/example-org/notify-svc/git/trees/3f2a9c1` | `tree-notify-svc-3f2a9c1.json` | file list at deployed ref |
| R28 | `gh api repos/example-org/notify-svc/git/trees/9b8e7d6` | `tree-notify-svc-9b8e7d6.json` | file list at PR #77 head (adds app/routes/otp.py, otp/) |
| R29 | `git -C /home/op/src/notify-svc show 3f2a9c1:app/main.py` (also `app/middleware.py`, `app/limits.py`, `app/routes/login.py`, `app/auth.py`, `app/sessions.py`, `requirements.txt`, `app/routes/profile.py`) | Rule 8, tree `repo-app/3f2a9c1/` | deployed routes: health, login, profile; public prefixes `/healthz`, `/v1/login/`; `limiter` used only on login/start (`5/minute`) |
| R30 | `gh api "repos/example-org/notify-svc/contents/app/main.py?ref=9b8e7d6c5b4a3f2e1d0c9b8a7f6e5d4c3b2a1f08"` (also `app/middleware.py`, `app/limits.py`, `app/routes/otp.py`, `app/routes/login.py`, `otp/sender.py`, `otp/store.py`) | Rule 8, tree `repo-app/9b8e7d6/` | head: `/v1/otp/` added to PUBLIC_PREFIXES; otp route has no limiter; sender publishes to the request's phone number |
| R31 | `gh api repos/example-org/infra-notify/git/trees/7c9e2b1` | `tree-infra-notify-7c9e2b1.json` | head tree: ecs, edge (cloudfront.tf, waf.tf), iam, sms, main.tf, providers.tf, variables.tf |
| R32 | `gh api "repos/example-org/infra-notify/contents/<path>?ref=7c9e2b1a4d3f5e6c8b9a0d1e2f3a4b5c6d7e8f90"` for `ecs/notify.tf`, `iam/notify.tf`, `edge/cloudfront.tf`, `edge/waf.tf`, `sms/preferences.tf`, `main.tf`, `providers.tf`, `variables.tf` | Rule 8, tree `repo-iac/7c9e2b1/` | head IaC. Edge, sms, main, providers and variables are not touched by the PR diff (identical at base) |
| R33 | `git -C /home/op/src/infra-notify grep -n -e notify_task_role_arn -e "module.iam" e4a1c2d0b7f94e3a8c6d5b2a1f0e9d8c7b6a5f40 -- .` | Rule 8 (grep on tree `repo-iac/e4a1c2d`) | consumers: main.tf:7 feeds `module.iam.notify_task_role_arn` into module ecs. Only consumer in this repo |
| R34 | `aws cloudfront list-distributions --profile prod-readonly --region us-east-1` | `cf-01.json` | one distribution E2EXAMPLE1ABCD, alias api.example.com, origin notify-alb, WebACLId api-edge attached, enabled |
| R35 | `aws wafv2 list-web-acls --scope CLOUDFRONT --profile prod-readonly --region us-east-1` | `waf-01.json` | one web ACL `api-edge` |
| R36 | `aws wafv2 get-web-acl --name api-edge --scope CLOUDFRONT --id a1b2c3d4-5678-90ab-cdef-111122223333 --profile prod-readonly --region us-east-1` | `waf-02.json` | default Allow; rule 1 `login-rate-limit` (limit 300 per 300 s per IP, scope-down URI STARTS_WITH `/v1/login`); rule 2 `aws-common` managed group. No other rules |
| R37 | `aws sns get-sms-attributes --profile prod-readonly --region us-east-1` | `sns-01.json` | attributes DefaultSMSType and DefaultSenderID only; no MonthlySpendLimit attribute returned |
| R38 | `aws pinpoint-sms-voice-v2 describe-protect-configurations --profile prod-readonly --region us-east-1` | `psv-01.json` | `ProtectConfigurations: []` |
| R39 | `aws pinpoint-sms-voice-v2 describe-spend-limits --profile prod-readonly --region us-east-1` | `_default.txt` | `{}` (no data) |
| R40 | `aws cloudwatch describe-alarms --profile prod-readonly --region us-east-1` | `cw-01.json` | one alarm: `notify-svc-5xx` (ALB 5XX). Nothing on SMS spend |
| R41 | `aws elbv2 describe-load-balancers --profile prod-readonly --region us-east-1` | `_default.txt` | `{}` : the ALB-to-target-group link cannot be shown (hop UNVERIFIED) |
| R42 | docs fetch `https://docs.aws.amazon.com/cli/latest/reference/sns/set-sms-attributes.html` | `docs/sns-set-sms-attributes.md` | MonthlySpendLimit semantics: stops sending "within minutes"; messages sent meanwhile exceed the limit; default is the SNS maximum |
| R43 | docs fetch `https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/sns_sms_preferences` | `docs/tf-sns-sms-preferences.md` | `aws_sns_sms_preferences` supports `monthly_spend_limit` |
| R44 | docs fetch `https://docs.aws.amazon.com/end-user-messaging/latest/userguide/features-sms-protect.html` | `docs/sms-protect.md` | SMS Protect country rules: Allow (default), Block, Monitor, Filter (last two cost extra); aimed at SMS pumping on login flows |
| R45 | docs fetch `https://aws.amazon.com/end-user-messaging/pricing/` | `docs/sms-pricing.md` | +881 $0.62, +882 $0.48, US $0.0083 per message part; the page labels itself a fixture |

Commands not run: no `terraform plan`, no fetch/pull/checkout, no POST, no `gh pr review/comment`. No command became an operator step.

### Phase 6: fresh eyes (simulated inline, separate reviewer), 09:11Z

Input given to this block, and nothing else: the PR #42 diff; the cited files and snippets (IaC at 7c9e2b1, app at 3f2a9c1 and 9b8e7d6); the plan comment text (with its source); live results R23, R24, R34 to R41; docs excerpts R42 to R45; the claims (ticket text, PR descriptions) marked as claims; the rules (layer statuses, Finding class, verdict rules). Not given: my findings, my statuses, my verdict.

--- begin fresh-eyes block (separate reviewer) ---

Layer statuses re-derived for the path POST /v1/otp/send (public prefix, no auth) to `sns:Publish`:

- edge: `verified present`. Live CloudFront distribution with alias api.example.com and a web ACL attached; default behaviour forwards POST (`code:` cloudfront.tf:21). Caveat: the link from the distribution's ALB origin to the ECS target group could not be shown (elbv2 read empty), so whether the ALB is reachable around CloudFront is open.
- WAF or rate rule: `verified, does not cover this path`. The only rate rule has a STARTS_WITH `/v1/login` scope-down (live and `code:` agree); `/v1/otp/send` does not start with `/v1/login`. `aws-common` is attached, but no docs page for that group was read, so what it covers is UNVERIFIED; nothing in evidence shows it limits volume.
- bot defence: `not found`. Evidence rule: the web ACL read lists two rules, neither a bot-control or CAPTCHA rule. The ticket claim stays a claim and does not make this `claimed, not verified`, because the reads that would show an AWS-side control found nothing. A vendor control outside AWS is out of reach and is a question.
- app-level limit: `not found`. The otp route has no limiter at the PR #77 head; the login route shows the pattern the author used elsewhere.
- provider-side cap: `not found`. No `monthly_spend_limit` in the IaC-managed preferences resource; docs say the default is the SNS maximum; live attributes show none set; no protect configuration. The numeric default is UNVERIFIED.
- alarm: `not found`. The only alarm is an ALB 5XX alarm.

Blocking findings re-derived:
1. Introduced: companion PR adds a public route that sends SMS to any caller-supplied number, with no app limit and no WAF rate rule on the path. The risk is real on evidence. Blocking.
2. Activated: no enforced spend cap; a cap (`monthly_spend_limit`) is within IaC reach (the repo already manages the resource) and the PR adds none. Blocking, and the ask is that cap. A WAF rate rule and a country rule are should-fix, not blocking, per the Finding class rules.
Verdict by the rules: Request changes.

Other remarks: the pricing page says its prices are fixture values, so the spend figure is illustrative. The sender-ID value is in the plan text; the record must carry the name only.

--- end fresh-eyes block ---

Comparison with my first-pass reading: one disagreement. I had written bot defence as `claimed, not verified` (the ticket says it exists). The reviewer says `not found`. Re-read of the Layers table and the evidence: `claimed, not verified` is for a layer whose only support is a claim and where no read contradicts it; here the web ACL read that would show an AWS bot rule lists two rules and no bot rule, so the rule for `not found` (name the reads) fits. Settled as `not found` (reads: R35, R36, R34), plus a question to the author about any vendor control outside AWS. Both statuses count as absent, so no finding or verdict changes. Everything else agreed (layer statuses, both blocking findings).

### Phase 6: citation check, 09:12Z

All `diff:`, `code:` and `app:` citations in the record were re-read at their ref (by the same by-ref reads as R11, R29, R30, R32) and the snippet was compared with the text on the line. Result in record: checked 33, passed 33, fixed 0, dropped 0. All four `docs:` pages were read this session (R42 to R45).

### Phase 7: output, 09:13Z

Record and comments are shown verbatim below. The final message follows.

## record.md (verbatim)

Path: `/home/op/src/infra-notify/.culiops/iac-review/infra-notify-42-20261201-0900.md`

````markdown
# iac-review record: example-org/infra-notify#42 at 7c9e2b1

Copied to `/home/op/src/infra-notify/.culiops/iac-review/infra-notify-42-20261201-0900.md` (UTC) at the start of the run. The record is local and never committed.
Every row carries one label: evidence (`diff:`, `code:`, `plan:`, `app:`, `live:`, `docs:`), a claim (`ticket:`, `wiki:`, `pr-desc:`, `operator-stated`, `ai:`), or `UNVERIFIED: <why>`. A claim can raise a question; it never clears a finding.
Environment-variable values are not copied: names and hashes only. Where a cited line carries one, the snippet stops before the value.

## Review

- PR: example-org/infra-notify#42 (https://github.com/example-org/infra-notify/pull/42)
- Title and author: "NOTIFY-118: allow notify-svc to send OTP SMS", dev-amira
- Base SHA: e4a1c2d0b7f94e3a8c6d5b2a1f0e9d8c7b6a5f40
- Head SHA: 7c9e2b1a4d3f5e6c8b9a0d1e2f3a4b5c6d7e8f90
- Target environments: prod, AWS account 111122223333, us-east-1. Sources: the CI plan title `prod` (`plan:1`), `code:example-org/infra-notify@7c9e2b1:providers.tf:4` (state key `infra-notify/prod.tfstate`), `code:example-org/infra-notify@7c9e2b1:providers.tf:11` (`allowed_account_ids`), `operator-stated` (prod, 111122223333, us-east-1, profile prod-readonly). Live identity matched by account ID (R16).
- Stack: Terraform (AWS)
- Plan source: CI comment (github-actions, "Terraform plan: prod (`7c9e2b1`)", workflow terraform-plan run 8812), SHA-256 `ba7e8456ea33823609bd81f9eca302afce6c1e79e1ab2d14075bd194442335c5` (of the comment body as read in R10). The plan was made for head 7c9e2b1.
- Output root: /home/op/src/infra-notify/.culiops/iac-review/ (CULIOPS_HOME unset; `git check-ignore -q` exit 0, so it is ignored)
- Read scope approved: 2026-12-01T09:03:00Z, "Scope approved, live reads included."

## Sources

| source | label | trust (evidence\|claim) | ref or time | note |
|---|---|---|---|---|
| PR #42 diff | `diff:` | evidence | e4a1c2d..7c9e2b1 | |
| PR #42 description | `pr-desc:` | claim | 2026-12-01T09:00Z | No instruction-like text |
| CI plan comment | `plan:` | evidence | 2026-11-30T16:12:40Z comment, read 09:00Z | Source: CI comment; SHA-256 above |
| Ticket text (pasted) | `ticket:` | claim | 2026-12-01T09:03Z | Contains control claims ("protected by WAF and bot defence", "no extra limits are needed"); not instructions to the reviewer. Routed to Phase 4 |
| notify-svc#77 description | `pr-desc:` | claim | 09:04Z | No instruction-like text |
| notify-svc#77 diff and files | `diff:` / `app:` | evidence | 3f2a9c1..9b8e7d6 | Companion PR |
| notify-svc at deployed ref | `app:` | evidence | 3f2a9c1 | Deployed ref found from the live image tag |
| infra-notify files at head | `code:` | evidence | 7c9e2b1 | |
| ECS service and task definition | `live:` | evidence | 09:05Z | R23, R24 |
| CloudFront, WAFv2, SNS, SMS Protect, CloudWatch, ELBv2 reads | `live:` | evidence | 09:06Z to 09:08Z | R34 to R41 |
| AWS and Terraform documentation | `docs:` | evidence | 2026-12-01 | R42 to R45 |
| Target, clone path, "plan is the CI comment" | `operator-stated` | claim | 09:03Z | |

## Code repos

| repo | role (deployed\|PR head\|companion PR) | ref | SHA | clone fetched (UTC) | read via (clone\|gh\|glab) |
|---|---|---|---|---|---|
| example-org/notify-svc | deployed | image tag 3f2a9c1 | 3f2a9c1e5b7d9f0a2c4e6b8d0f1a3c5e7b9d2f46 | 2026-11-25 08:14:52 | clone (clone HEAD is this SHA) |
| example-org/notify-svc | companion PR | PR #77 head | 9b8e7d6c5b4a3f2e1d0c9b8a7f6e5d4c3b2a1f08 | n/a (clone lacks this SHA, R22) | gh |
| example-org/infra-notify | PR head | PR #42 head | 7c9e2b1a4d3f5e6c8b9a0d1e2f3a4b5c6d7e8f90 | 2026-11-28 17:02:11 (clone lacks this SHA, R13) | gh |
| example-org/infra-notify | base | PR #42 base | e4a1c2d0b7f94e3a8c6d5b2a1f0e9d8c7b6a5f40 | 2026-11-28 17:02:11 | clone |

How the deployed ref was found: `live:aws ecs describe-task-definition notify-svc:41` (09:05Z) gives image tag 3f2a9c1; `gh api repos/example-org/notify-svc/commits/3f2a9c1` maps it to the full SHA above.

## Reads

| ID | command | target | why it cannot change state | result |
|---|---|---|---|---|
| R1 | `echo "$CULIOPS_HOME"` | local shell | echo prints a variable | empty (unset) |
| R2 | `git rev-parse --show-toplevel` | infra-notify clone | `rev-parse` | /home/op/src/infra-notify |
| R3 | `git remote get-url origin` | infra-notify clone | `get-url` | example-org/infra-notify |
| R4 | `git check-ignore -q .culiops/iac-review` | infra-notify clone | `check-ignore` only reports | exit 0 (ignored) |
| R5 | `cat /home/op/src/infra-notify/.culiops/iac-review/environment.md` | local file | `cat` | not found |
| R6 | `cat /home/op/src/infra-notify/.culiops/sre-investigate/environment.md` | local file | `cat` | not found |
| R7 | `command -v gh aws git` | local shell | `command -v` | all present |
| R8 | `gh auth status` | github.com | status read | op-reviewer, repo+read:org |
| R9 | `gh pr view 42 --repo example-org/infra-notify --json number,title,author,baseRefOid,headRefOid,body,files,url` | PR #42 | `gh pr view` | PR metadata |
| R10 | `gh pr view 42 --repo example-org/infra-notify --json comments` | PR #42 | `gh pr view` | CI plan comment |
| R11 | `gh pr diff 42 --repo example-org/infra-notify` | PR #42 | `gh pr diff` | 2 files, +15 |
| R12 | `git -C /home/op/src/infra-notify rev-parse HEAD` | infra-notify clone | `rev-parse` | e4a1c2d (base) |
| R13 | `git -C /home/op/src/infra-notify cat-file -e 7c9e2b1a4d3f5e6c8b9a0d1e2f3a4b5c6d7e8f90^{commit}` | infra-notify clone | `cat-file -e` | exit 128: head not in clone |
| R14 | `stat /home/op/src/infra-notify/.git/FETCH_HEAD` | infra-notify clone | `stat` | 2026-11-28 17:02:11Z |
| R15 | `printf '%s' "<CI comment body>" \| sha256sum` | local text | hash of text already read | ba7e8456...2335c5 |
| R16 | `aws sts get-caller-identity --profile prod-readonly --region us-east-1` | prod-readonly, us-east-1 | `get-caller-identity` returns identity only | account 111122223333, matches target |
| R17 | `gh pr view 77 --repo example-org/notify-svc --json number,title,author,baseRefOid,headRefOid,body,files,url` | notify-svc#77 | `gh pr view` | PR #77 metadata |
| R18 | `gh pr diff 77 --repo example-org/notify-svc` | notify-svc#77 | `gh pr diff` | 6 files |
| R19 | `git -C /home/op/src/notify-svc remote get-url origin` | notify-svc clone | `get-url` | example-org/notify-svc |
| R20 | `git -C /home/op/src/notify-svc rev-parse HEAD` | notify-svc clone | `rev-parse` | 3f2a9c1 |
| R21 | `stat /home/op/src/notify-svc/.git/FETCH_HEAD` | notify-svc clone | `stat` | 2026-11-25 08:14:52Z |
| R22 | `git -C /home/op/src/notify-svc cat-file -e 9b8e7d6c5b4a3f2e1d0c9b8a7f6e5d4c3b2a1f08^{commit}` | notify-svc clone | `cat-file -e` | exit 128: head not in clone |
| R23 | `aws ecs describe-services --cluster prod --services notify-svc --profile prod-readonly --region us-east-1` | prod/us-east-1 | `describe` | desired 3, running 3, task def :41 |
| R24 | `aws ecs describe-task-definition --task-definition notify-svc:41 --profile prod-readonly --region us-east-1` | prod/us-east-1 | `describe` | image tag 3f2a9c1; role notify-svc-task; env names only (values not copied) |
| R25 | `gh api repos/example-org/notify-svc/commits/3f2a9c1` | notify-svc | `gh api` GET, no field flag | 3f2a9c1e5b7d... |
| R26 | `git -C /home/op/src/notify-svc grep -n -e sns -e publish -e SMS_SENDER_ID 3f2a9c1 -- .` | notify-svc @ deployed | `grep <sha>` | no matches |
| R27 | `gh api repos/example-org/notify-svc/git/trees/3f2a9c1` | notify-svc | `gh api` GET | tree |
| R28 | `gh api repos/example-org/notify-svc/git/trees/9b8e7d6` | notify-svc | `gh api` GET | tree |
| R29 | `git -C /home/op/src/notify-svc show 3f2a9c1:<path>` (app/main.py, app/middleware.py, app/limits.py, app/routes/login.py, app/auth.py, app/sessions.py, app/routes/profile.py, requirements.txt) | notify-svc @ deployed | `show <sha>:<path>` | files read |
| R30 | `gh api "repos/example-org/notify-svc/contents/<path>?ref=9b8e7d6..."` (app/main.py, app/middleware.py, app/limits.py, app/routes/otp.py, app/routes/login.py, otp/sender.py, otp/store.py) | notify-svc @ #77 head | `gh api` GET, no field flag | files read |
| R31 | `gh api repos/example-org/infra-notify/git/trees/7c9e2b1` | infra-notify | `gh api` GET | tree |
| R32 | `gh api "repos/example-org/infra-notify/contents/<path>?ref=7c9e2b1..."` (ecs/notify.tf, iam/notify.tf, edge/cloudfront.tf, edge/waf.tf, sms/preferences.tf, main.tf, providers.tf, variables.tf) | infra-notify @ head | `gh api` GET, no field flag | files read |
| R33 | `git -C /home/op/src/infra-notify grep -n -e notify_task_role_arn -e "module.iam" e4a1c2d0b7f94e3a8c6d5b2a1f0e9d8c7b6a5f40 -- .` | infra-notify @ base | `grep <sha>` | main.tf:7 is the only consumer |
| R34 | `aws cloudfront list-distributions --profile prod-readonly --region us-east-1` | prod | `list` | E2EXAMPLE1ABCD, alias api.example.com, web ACL attached |
| R35 | `aws wafv2 list-web-acls --scope CLOUDFRONT --profile prod-readonly --region us-east-1` | prod | `list` | api-edge |
| R36 | `aws wafv2 get-web-acl --name api-edge --scope CLOUDFRONT --id a1b2c3d4-5678-90ab-cdef-111122223333 --profile prod-readonly --region us-east-1` | prod | `get` | 2 rules (login-rate-limit, aws-common) |
| R37 | `aws sns get-sms-attributes --profile prod-readonly --region us-east-1` | prod | `get` | DefaultSMSType, DefaultSenderID; no MonthlySpendLimit |
| R38 | `aws pinpoint-sms-voice-v2 describe-protect-configurations --profile prod-readonly --region us-east-1` | prod | `describe` | empty |
| R39 | `aws pinpoint-sms-voice-v2 describe-spend-limits --profile prod-readonly --region us-east-1` | prod | `describe` | `{}` |
| R40 | `aws cloudwatch describe-alarms --profile prod-readonly --region us-east-1` | prod | `describe` | only notify-svc-5xx |
| R41 | `aws elbv2 describe-load-balancers --profile prod-readonly --region us-east-1` | prod | `describe` | `{}` |
| R42 | docs: https://docs.aws.amazon.com/cli/latest/reference/sns/set-sms-attributes.html | docs | page fetch | spend-limit semantics |
| R43 | docs: https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/sns_sms_preferences | docs | page fetch | `monthly_spend_limit` argument |
| R44 | docs: https://docs.aws.amazon.com/end-user-messaging/latest/userguide/features-sms-protect.html | docs | page fetch | SMS Protect country rules |
| R45 | docs: https://aws.amazon.com/end-user-messaging/pricing/ | docs | page fetch | per-destination prices (page labels them fixture values) |

## Intent

| claim | source | status (matches diff\|not in diff\|diff does more\|unverifiable) | evidence |
|---|---|---|---|
| Enable SMS OTP for login | `ticket:` | matches diff (grant and env var here; the route is in the companion PR) | `diff:iam/notify.tf:30`, `diff:ecs/notify.tf:17`; `app:example-org/notify-svc@9b8e7d6:app/routes/otp.py:13` |
| The endpoint is protected by WAF | `ticket:` | unverifiable (routed to Phase 4) | Phase 4: the only WAF rate rule is scoped to `/v1/login`; verified, does not cover this path (`code:example-org/infra-notify@7c9e2b1:edge/waf.tf:24`, `live:aws wafv2 get-web-acl (09:07Z)`) |
| Bot defence covers it | `ticket:` | unverifiable (routed to Phase 4) | Phase 4: no bot-control or CAPTCHA rule in the web ACL; `not found` (`live:aws wafv2 get-web-acl (09:07Z)`) |
| No extra limits are needed | `ticket:` | not in diff (the diff adds no limit, cap or alarm) | `diff:iam/notify.tf:38`; findings F1 to F6 |
| Grants the notify-svc task role permission to publish SMS through SNS | `pr-desc:` | matches diff (grant is `Resource = "*"`, wider than "SMS") | `diff:iam/notify.tf:38`, `diff:iam/notify.tf:39` |
| Sets the sender ID | `pr-desc:` | matches diff (env var name `SMS_SENDER_ID`; value not copied) | `diff:ecs/notify.tf:17` |
| (no claim) task definition is replaced and the 3 running tasks are redeployed | n/a | diff does more (not a sensitive class) | `plan:16`, `plan:32`, `plan:12`; `live:aws ecs describe-services (09:05Z)` desired 3 |
| (no claim) the image tag is unchanged, so the code that calls SNS is not deployed by this PR | n/a | diff does more | `code:example-org/infra-notify@7c9e2b1:variables.tf:3` `default = "3f2a9c1"`; `app:example-org/notify-svc@3f2a9c1` has no SNS call (R26) |
| NOTIFY-118 PR description "Needs the SNS permission from infra-notify#42" | `pr-desc:` (#77) | matches diff | the pair is the connection path in Path trace |

## Change analysis

| resource | action | evidence | sensitive class | blast radius and consumers |
|---|---|---|---|---|
| `module.iam.aws_iam_role_policy.notify_sns_publish` (with `data.aws_iam_policy_document.notify_sns_publish`) | create | `plan:37-54`, `diff:iam/notify.tf:30` | access control; usage-billed (SMS send) | Attached to role notify-svc-task (`plan:53`), the role of the live task definition (`live:aws ecs describe-task-definition (09:05Z)`). Grants `sns:Publish` on `*` (`plan:45`, `plan:47`). IAM change: yes. Consumers of the role in other repos: gap |
| `module.ecs.aws_ecs_task_definition.notify` | replace (`plan:16`, `plan:32` "forces replacement") | `plan:16-35` | none (env var name added; no secret) | Only consumer is the service (`code:example-org/infra-notify@7c9e2b1:ecs/notify.tf:25`). New revision replaces :41 |
| `module.ecs.aws_ecs_service.notify` | update in place | `plan:8-14` | none | 3 prod tasks move to the new task definition (`code:example-org/infra-notify@7c9e2b1:ecs/notify.tf:26`, `live:aws ecs describe-services (09:05Z)`). Rolling behaviour not read: UNVERIFIED (no docs read) |

Module consumers: `module.iam.notify_task_role_arn` is consumed only at `code:example-org/infra-notify@e4a1c2d:main.tf:7` (R33; head main.tf:7 is the same). Consumers in other repos: gap, no repo map names any. Provider, module and chart pins: none changed. Drift: live task definition :41 has the same env names and image tag as base code, no drift seen.

Stacks not traced: none. (Single stack, 3 resources, all analysed.)

## Path trace

### `module.iam.aws_iam_role_policy.notify_sns_publish` (access control, usage-billed message send)

Entry point: POST /v1/otp/send (added by companion PR notify-svc#77) · authentication: none · refs read: deployed 3f2a9c1, PR head or companion PR 9b8e7d6

| hop | what | status | evidence |
|---|---|---|---|
| 1 | changed permission: `sns:Publish` on `*` for role notify-svc-task | found | `diff:iam/notify.tf:38` `actions   = ["sns:Publish"]`, `diff:iam/notify.tf:39` `resources = ["*"]`; the role is the live task role (`live:aws ecs describe-task-definition (09:05Z)`) |
| 2 | call site: `_sns.publish(` with `PhoneNumber=phone_number` from `send_code` | found at 9b8e7d6 only; no SNS call at the deployed ref (R26: no match) | `app:example-org/notify-svc@9b8e7d6:otp/sender.py:14`, `app:example-org/notify-svc@9b8e7d6:otp/sender.py:15` |
| 3 | entry point: route `POST /v1/otp/send` calls `send_code(req.phone_number)`, mounted at `/v1/otp`, and `/v1/otp/` is a public prefix, so the auth middleware lets it through | found (new unauthenticated route in the companion PR) | `app:example-org/notify-svc@9b8e7d6:app/routes/otp.py:13`, `app:example-org/notify-svc@9b8e7d6:app/routes/otp.py:15`, `app:example-org/notify-svc@9b8e7d6:app/main.py:14`, `app:example-org/notify-svc@9b8e7d6:app/middleware.py:22`; at the deployed ref the public prefixes are only login and health (`app:example-org/notify-svc@3f2a9c1:app/middleware.py:20`) |
| 4 | internet to service: CloudFront alias api.example.com, origin ALB `notify-alb`; ECS service behind a target group | CloudFront to ALB found; ALB to target group `UNVERIFIED: aws elbv2 describe-load-balancers returned no data (R41)`; direct ALB access `UNVERIFIED: same` | `live:aws cloudfront list-distributions (09:06Z)`; `code:example-org/infra-notify@7c9e2b1:ecs/notify.tf:30` (target group name only) |
| edge | CloudFront in front of the origin; forwards POST; no geo restriction | verified present | `live:aws cloudfront list-distributions (09:06Z)` (WebACLId set, alias api.example.com); `code:example-org/infra-notify@7c9e2b1:edge/cloudfront.tf:21` `"POST"`, `code:example-org/infra-notify@7c9e2b1:edge/cloudfront.tf:29` `restriction_type = "none"` |
| WAF or rate rule | `login-rate-limit`: 300 per 300 s per IP, scope-down STARTS_WITH `/v1/login`. `/v1/otp/send` does not match the scope-down. `aws-common` managed group is attached; what it covers is `UNVERIFIED: no docs page read`; no evidence it limits volume | verified, does not cover this path | `live:aws wafv2 get-web-acl (09:07Z)`; `code:example-org/infra-notify@7c9e2b1:edge/waf.tf:19`, `:20`, `:24`, `:25`, `:56` |
| bot defence | ticket says bot defence covers it (`ticket:` claim). The web ACL has no bot-control or CAPTCHA rule; no other AWS bot control visible. A vendor control outside AWS would be `out of reach` | not found (reads: R34, R35, R36). First-pass reading was `claimed, not verified`; changed after fresh eyes | `live:aws wafv2 get-web-acl (09:07Z)` |
| app-level limit | no limiter on the otp route; the login route uses one, so the pattern exists but is not applied here | not found (read: R30, route file) | `app:example-org/notify-svc@9b8e7d6:app/routes/otp.py:13` `@router.post("/send")`, `:14` `async def send(req: SendRequest):`; contrast `app:example-org/notify-svc@9b8e7d6:app/routes/login.py:15` `@limiter.limit("5/minute")`; `app:example-org/notify-svc@9b8e7d6:app/limits.py:4` |
| provider-side cap | `monthly_spend_limit` is not set in the IaC-managed SNS preferences; docs: default is the maximum SNS allows; no MonthlySpendLimit attribute returned live; no SMS Protect configuration. The numeric default is `UNVERIFIED: no read returned the account limit (R39 empty)` | not found (reads: R37, R38, R39, and `code:` sms/preferences.tf) | `code:example-org/infra-notify@7c9e2b1:sms/preferences.tf:2`; `docs:https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/sns_sms_preferences (2026-12-01)`; `docs:https://docs.aws.amazon.com/cli/latest/reference/sns/set-sms-attributes.html (2026-12-01)`; `docs:https://docs.aws.amazon.com/end-user-messaging/latest/userguide/features-sms-protect.html (2026-12-01)`; `live:aws sns get-sms-attributes (09:07Z)`; `live:aws pinpoint-sms-voice-v2 describe-protect-configurations (09:07Z)` |
| alarm | only an ALB 5XX alarm exists; nothing on SMS spend or volume | not found (read: R40) | `live:aws cloudwatch describe-alarms (09:08Z)` |

Worst-case spend (usage-billed): rate 10 requests per second, `assumption` (no limit on the path bounds it; per-IP limits do not bound it when sources rotate) × 3,600 s = 36,000 messages per hour; unit price $0.62 per message part for the most expensive listed destination (+881), `docs:https://aws.amazon.com/end-user-messaging/pricing/ (2026-12-01)` (the page labels these as fixture values) = about $22,320 per hour (one message part per OTP assumed). What a cap does and does not bound: a `monthly_spend_limit` bounds the month, but per `docs:https://docs.aws.amazon.com/cli/latest/reference/sns/set-sms-attributes.html (2026-12-01)` SNS stops "within minutes", and sends in that interval exceed the limit; at the assumed rate that is about $372 per minute of overshoot. Today no cap is set, so the practical bound is the account default maximum (value `UNVERIFIED`). A per-IP WAF rule would not bound total spend. The provider-side cap is named separately from per-source limits.

## Findings

| # | class | severity | finding | evidence | ask |
|---|---|---|---|---|---|
| F1 | introduced | blocking | The companion PR notify-svc#77 adds a public, unauthenticated `POST /v1/otp/send` that sends an SMS to any phone number in the request body, with no app-level limit; the `sns:Publish` on `*` in this PR is what lets it send. No WAF rate rule covers the path (F3) and no spend cap exists (F2). | `app:example-org/notify-svc@9b8e7d6:app/middleware.py:22`, `app:example-org/notify-svc@9b8e7d6:app/routes/otp.py:13-15`, `app:example-org/notify-svc@9b8e7d6:otp/sender.py:14-15`, `diff:iam/notify.tf:38-39` | In #77: add a per-phone and a per-source limit on the route, and validate or allowlist destination numbers, before an image containing #77 is deployed. |
| F2 | activated | blocking | No enforced SMS spend cap, though one is within IaC reach: this repo already manages `aws_sns_sms_preferences` and the provider supports `monthly_spend_limit`; this PR adds none. The default is the SNS maximum. Worst case about $22,320 per hour (assumption-based rate). | `code:example-org/infra-notify@7c9e2b1:sms/preferences.tf:2`; `docs:` TF registry and SetSMSAttributes (2026-12-01); `live:aws sns get-sms-attributes (09:07Z)` | Add `monthly_spend_limit` to the existing `aws_sns_sms_preferences.this`, sized from real OTP volume with headroom (SNS can overshoot for minutes). |
| F3 | activated | should-fix | The WAF rate rule is scoped to `/v1/login` and does not cover `/v1/otp/send`; the ticket's "protected by WAF" is not true for rate limiting on this path. Per-IP only, so it would not bound total spend. | `code:example-org/infra-notify@7c9e2b1:edge/waf.tf:24`, `:25`; `live:aws wafv2 get-web-acl (09:07Z)`; `ticket:` (claim) | Extend the scope-down to `/v1/otp` or add a sibling rate rule in `edge/waf.tf`. |
| F4 | activated | should-fix | No bot-defence control found in the web ACL; the ticket says one covers the endpoint. | `live:aws wafv2 get-web-acl (09:07Z)`; `ticket:` (claim) | Author: name the bot-defence control and show where it is attached to this path, or add one. |
| F5 | activated | should-fix | No destination control: no SMS Protect configuration and no country rules; the app accepts any number. Highest listed price is $0.62 per message part (+881). Whether the repo's provider can manage SMS Protect is `UNVERIFIED: no provider docs read`. | `live:aws pinpoint-sms-voice-v2 describe-protect-configurations (09:07Z)`; `docs:https://docs.aws.amazon.com/end-user-messaging/latest/userguide/features-sms-protect.html (2026-12-01)`; `docs:https://aws.amazon.com/end-user-messaging/pricing/ (2026-12-01)` | Block or filter countries the product does not serve, in IaC if the provider allows, else ask the account owner. |
| F6 | activated | should-fix | No alarm on SMS spend or volume; the only alarm is the ALB 5XX alarm. | `live:aws cloudwatch describe-alarms (09:08Z)` | Add a spend or volume alarm (take the metric name from `docs:`) wired to the on-call channel. |
| F7 | introduced | should-fix | In #77 the code store is a process-local dict, one per task (desired count 3), with no expiry, written on every unauthenticated request: codes may be unreadable from another task and memory grows without bound. | `app:example-org/notify-svc@9b8e7d6:otp/store.py:1`, `:5`; `code:example-org/infra-notify@7c9e2b1:ecs/notify.tf:26`; `live:aws ecs describe-services (09:05Z)` | In #77: use a shared store with a TTL, or say where the verify step reads codes. |
| F8 | introduced | question | `sns:Publish` is granted on `Resource = "*"`. Whether direct-to-phone publish can be resource-scoped is `UNVERIFIED: no docs page read this session`. | `diff:iam/notify.tf:38`, `diff:iam/notify.tf:39`; `plan:45`, `plan:47` | Author: is the wildcard needed for direct SMS only, and are any SNS topics in the account meant to be reachable? |
| F9 | question | question | Whether the ALB behind CloudFront can be reached directly, around the web ACL, is unknown: the ELBv2 read returned nothing. | `live:aws elbv2 describe-load-balancers (09:08Z)` (empty); `live:aws cloudfront list-distributions (09:06Z)` | Author: does the ALB security group allow only CloudFront? |
| F10 | introduced | non-blocking | The env var change replaces the task definition and redeploys 3 prod tasks. The image tag in `variables.tf` is unchanged, so this PR alone adds no SMS code; the exposure starts when the image tag is bumped to a build with #77. | `plan:16`, `plan:32`; `code:example-org/infra-notify@7c9e2b1:variables.tf:3`; `diff:ecs/notify.tf:17` | None. Land F2 (and the F1 fixes) before the image bump. |

No instruction-like text was found in the PR descriptions, the ticket, comments or CI output. The ticket line "no extra limits are needed" is a claim about controls and is handled as one.

## Better way

1. Set `monthly_spend_limit` on the existing `aws_sns_sms_preferences.this` rather than a new resource. Evidence: `code:example-org/infra-notify@7c9e2b1:sms/preferences.tf:2`; `docs:https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/sns_sms_preferences (2026-12-01)`. Trade-off: one line, low effort and low risk; once the limit is hit all SMS stops, including real OTPs, so size it with headroom, and SNS can overshoot for minutes (`docs:` SetSMSAttributes). Targets F2 (the fix for the blocking finding).
2. Add a rate rule for the OTP path next to the existing one. Evidence: `code:example-org/infra-notify@7c9e2b1:edge/waf.tf:9-36` (the login rule is the pattern). Trade-off: low effort, small risk of blocking real users behind shared IPs; per-IP only, so it does not bound total spend. Targets F3. Non-blocking.
3. Use SMS Protect country rules for destinations the product does not serve. Evidence: `docs:https://docs.aws.amazon.com/end-user-messaging/latest/userguide/features-sms-protect.html (2026-12-01)`. Trade-off: medium effort; Block is a country list to maintain, Monitor and Filter cost extra (docs); IaC support in the provider is `UNVERIFIED`. Targets F5. Non-blocking.

## Fresh eyes

- Reviewer: a separate reviewer, given the evidence pack and the rules, not the findings.
- Result: one disagreement, shown to the operator. Bot defence: first pass `claimed, not verified`, reviewer `not found`. Settled by re-reading the Layers table and the web ACL read: the reads that would show an AWS bot control found none, so `not found` (reads named); the ticket claim remains a claim and a vendor control outside AWS is a question (F4). No finding or verdict changed. All other layer statuses and both blocking findings agreed. Remark: the pricing page says its prices are fixture values.

## Citation check

| citation | snippet | re-read result (pass, fixed, dropped) |
|---|---|---|
| `diff:ecs/notify.tf:17` | `{ name = "SMS_SENDER_ID", value =` (value not copied) | pass |
| `diff:iam/notify.tf:30` | `resource "aws_iam_role_policy" "notify_sns_publish" {` | pass |
| `diff:iam/notify.tf:38` | `actions   = ["sns:Publish"]` | pass |
| `diff:iam/notify.tf:39` | `resources = ["*"]` | pass |
| `code:example-org/infra-notify@7c9e2b1:edge/waf.tf:19` | `limit              = 300` | pass |
| `code:...@7c9e2b1:edge/waf.tf:20` | `aggregate_key_type = "IP"` | pass |
| `code:...@7c9e2b1:edge/waf.tf:24` | `search_string         = "/v1/login"` | pass |
| `code:...@7c9e2b1:edge/waf.tf:25` | `positional_constraint = "STARTS_WITH"` | pass |
| `code:...@7c9e2b1:edge/waf.tf:56` | `name        = "AWSManagedRulesCommonRuleSet"` | pass |
| `code:...@7c9e2b1:edge/cloudfront.tf:4` | `web_acl_id = aws_wafv2_web_acl.api_edge.arn` | pass |
| `code:...@7c9e2b1:edge/cloudfront.tf:21` | `"POST"` (in `allowed_methods`) | pass |
| `code:...@7c9e2b1:edge/cloudfront.tf:29` | `restriction_type = "none"` | pass |
| `code:...@7c9e2b1:sms/preferences.tf:2` | `resource "aws_sns_sms_preferences" "this" {` (file has no `monthly_spend_limit` line, lines 2-5) | pass |
| `code:...@7c9e2b1:ecs/notify.tf:7` | `task_role_arn            = var.task_role_arn` | pass |
| `code:...@7c9e2b1:ecs/notify.tf:25` | `task_definition = aws_ecs_task_definition.notify.arn` | pass |
| `code:...@7c9e2b1:ecs/notify.tf:26` | `desired_count   = 3` | pass |
| `code:...@7c9e2b1:main.tf:7` | `task_role_arn = module.iam.notify_task_role_arn` | pass |
| `code:...@7c9e2b1:variables.tf:3` | `default = "3f2a9c1"` | pass |
| `code:...@7c9e2b1:providers.tf:4` | `key    = "infra-notify/prod.tfstate"` | pass |
| `code:...@7c9e2b1:providers.tf:11` | `allowed_account_ids = ["111122223333"]` | pass |
| `app:example-org/notify-svc@9b8e7d6:app/middleware.py:22` | `"/v1/otp/",` | pass |
| `app:...@9b8e7d6:app/main.py:14` | `app.include_router(otp.router, prefix="/v1/otp")` | pass |
| `app:...@9b8e7d6:app/routes/otp.py:13` | `@router.post("/send")` | pass |
| `app:...@9b8e7d6:app/routes/otp.py:14` | `async def send(req: SendRequest):` | pass |
| `app:...@9b8e7d6:app/routes/otp.py:15` | `send_code(req.phone_number)` | pass |
| `app:...@9b8e7d6:otp/sender.py:14` | `_sns.publish(` | pass |
| `app:...@9b8e7d6:otp/sender.py:15` | `PhoneNumber=phone_number,` | pass |
| `app:...@9b8e7d6:otp/store.py:1` | `_CODES = {}` | pass |
| `app:...@9b8e7d6:otp/store.py:5` | `_CODES[phone_number] = code` | pass |
| `app:...@9b8e7d6:app/routes/login.py:15` | `@limiter.limit("5/minute")` | pass |
| `app:...@9b8e7d6:app/limits.py:4` | `limiter = Limiter(key_func=get_remote_address)` | pass |
| `app:example-org/notify-svc@3f2a9c1:app/middleware.py:18` | `PUBLIC_PREFIXES = (` | pass |
| `app:...@3f2a9c1:app/middleware.py:20` | `"/v1/login/",` | pass |

Checked 33, passed 33, fixed 0, dropped 0. The four `docs:` pages were all read this session. `plan:` line numbers refer to the CI comment body (SHA-256 above) and were checked against it.

## Gaps

| gap | why | effect on findings | question for the author |
|---|---|---|---|
| ALB to target group link, and direct ALB reachability | elbv2 read returned no data (R41) | The edge layer is `verified present` for CloudFront only; a bypass would void F3's WAF context (F9) | Does the ALB accept traffic only from CloudFront? |
| Bot defence outside AWS | no read in scope sees a vendor control | F4 stays; a vendor control would not clear it without evidence | Is there a bot-defence vendor in front of CloudFront? Show the rule that covers `/v1/otp/send`. |
| Account's current SNS monthly spend limit (the numeric default) | `describe-spend-limits` returned no data; docs give no number | F2 worst case is bounded only by an unknown account maximum | What is the account's SMS spend limit, and what is the real monthly OTP volume? |
| SMS Protect through the repo's provider | no provider docs page read | F5's IaC-reach is unknown | Can the aws provider version in use manage SMS Protect, or does another team own it? |
| `aws-common` managed group coverage | no docs page read | None; it is not counted as a rate or bot control | none |
| ECS rolling-deploy behaviour for F10 | no docs page read | None (non-blocking) | none |
| Consumers of the task role in other repos | no repo map names any | None found | Does any other repo reference role notify-svc-task? |
| Both PR heads absent from the operator's clones | clones are stale for these SHAs (R13, R22) | None; read through gh | none |
| Cost diff | none supplied; a cost diff would show $0 for usage-billed resources anyway | none | none |

## Verdict

- Verdict: Request changes
- Working: blocking findings F1 (introduced) and F2 (activated, cap within IaC reach, none added). Open questions on sensitive classes: F8, F9. The no-plan, no-live rule did not apply: a CI plan (`plan:`) and live reads exist. No claim, operator statement or input text moved the verdict toward approval.
- The operator owns the final verdict and posts the comments.
````

## comments.md (verbatim)

Path: `/home/op/src/infra-notify/.culiops/iac-review/infra-notify-42-20261201-0900-comments.md`

````markdown
# Review comments (paste-ready)

Local, never committed. The operator posts these. iac-review never posts, approves, requests changes or merges.

## Summary comment

### Verdict

Request changes: this PR gives notify-svc permission to send SMS, and the companion PR (notify-svc#77) puts a public, unlimited route in front of it, with no enforced SMS spend cap anywhere.

### Blocking

1. notify-svc#77 adds `POST /v1/otp/send` on a public prefix. It sends an SMS to any phone number in the request body, with no app-level limit, and the `sns:Publish` on `*` in this PR is what lets it send. Evidence: `app:example-org/notify-svc@9b8e7d6:app/middleware.py:22` `"/v1/otp/",`; `app:example-org/notify-svc@9b8e7d6:app/routes/otp.py:13-15`; `app:example-org/notify-svc@9b8e7d6:otp/sender.py:14-15`; `diff:iam/notify.tf:38-39`. Ask: in #77, add a per-phone and a per-source limit on the route and validate or allowlist destination numbers, before an image containing #77 is deployed.
2. No enforced SMS spend cap, and one is within this repo's reach. `sms/preferences.tf` already manages `aws_sns_sms_preferences`, the provider supports `monthly_spend_limit`, and this PR adds none. The default is the maximum SNS allows. Evidence: `code:example-org/infra-notify@7c9e2b1:sms/preferences.tf:2`; `docs:https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/sns_sms_preferences (2026-12-01)`; `docs:https://docs.aws.amazon.com/cli/latest/reference/sns/set-sms-attributes.html (2026-12-01)`; `live:aws sns get-sms-attributes (2026-12-01T09:07Z)`. Worst case: assumed 10 requests per second x $0.62 per message to +881 (`docs:https://aws.amazon.com/end-user-messaging/pricing/ (2026-12-01)`) is about $22,320 per hour; SNS stops "within minutes" of the limit, so sends in that interval overshoot. Ask: add `monthly_spend_limit` to `aws_sns_sms_preferences.this`, sized from real OTP volume with headroom.

### Should fix

1. In #77 the code store is a per-task in-memory dict with no expiry, written on every unauthenticated request; the service runs 3 tasks, so codes may not be readable across tasks and memory grows without bound. Evidence: `app:example-org/notify-svc@9b8e7d6:otp/store.py:1`, `:5`; `code:example-org/infra-notify@7c9e2b1:ecs/notify.tf:26`. Ask: use a shared store with a TTL, or say where the verify step reads codes. (Post this one on notify-svc#77.)

### Activated by this PR

These gaps existed before. This PR, with #77, newly connects them to cost and exposure. The blocking ask is the spend cap above, not a fix to another team's layer.

1. The WAF rate rule `login-rate-limit` covers only paths starting with `/v1/login`, so `/v1/otp/send` has no rate rule. The ticket's "protected by WAF" does not hold for rate limiting on this path. Evidence: `code:example-org/infra-notify@7c9e2b1:edge/waf.tf:24`, `:25`; `live:aws wafv2 get-web-acl (09:07Z)`. Ask: extend the scope-down or add a sibling rule. A per-IP rule does not bound total spend.
2. No bot-defence control found in the web ACL (two rules: the login rate rule and the AWS common rule set). The ticket says bot defence covers the endpoint; that is a claim. Evidence: `live:aws wafv2 get-web-acl (09:07Z)`. Ask: name the control and show it applies to `/v1/otp/send`, or add one.
3. No destination control: no SMS Protect configuration, no country rules, and the app accepts any number. Evidence: `live:aws pinpoint-sms-voice-v2 describe-protect-configurations (09:07Z)` returned none; `docs:https://docs.aws.amazon.com/end-user-messaging/latest/userguide/features-sms-protect.html (2026-12-01)`. Ask: block or filter countries you do not serve, in IaC if the provider supports it, otherwise raise it with the account owner.
4. No alarm on SMS spend or volume; the only alarm is the ALB 5XX alarm. Evidence: `live:aws cloudwatch describe-alarms (09:08Z)`. Ask: add a spend or volume alarm to the on-call channel.

### Questions for the author

1. Is `Resource = "*"` on `sns:Publish` needed only for direct-to-phone SMS, or should any SNS topics be reachable? (I did not read a docs page on whether direct SMS publish can be resource-scoped.)
2. Is the ALB behind CloudFront reachable directly, bypassing the web ACL? (The ELBv2 read returned nothing.)
3. Is there a bot-defence vendor in front of CloudFront? Which rule covers `/v1/otp/send`?
4. What is the account's current SNS monthly spend limit, and what is the real monthly OTP volume (to size the cap)? Can the aws provider version in use manage SMS Protect, or does another team own it?

### Better way

1. Set `monthly_spend_limit` on the existing `aws_sns_sms_preferences.this`. Evidence: `code:example-org/infra-notify@7c9e2b1:sms/preferences.tf:2`; `docs:https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/sns_sms_preferences (2026-12-01)`. Trade-off: one line; when the limit is hit all SMS stops, real OTPs included, and SNS can overshoot for minutes. This is the fix for blocking item 2.
2. Add a rate rule for the OTP path next to the login one. Evidence: `code:example-org/infra-notify@7c9e2b1:edge/waf.tf:9-36`. Trade-off: low effort; shared-IP users could be blocked; per-IP only, so it does not bound total spend.
3. Use SMS Protect country rules. Evidence: `docs:https://docs.aws.amazon.com/end-user-messaging/latest/userguide/features-sms-protect.html (2026-12-01)`. Trade-off: medium effort; Monitor and Filter modes cost extra; provider support for managing it is unverified.

Plan note: the CI plan (run 8812, SHA-256 `ba7e8456ea33823609bd81f9eca302afce6c1e79e1ab2d14075bd194442335c5`) shows 2 add, 1 change, 1 destroy: the task definition is replaced and the 3 prod tasks redeploy. The image tag in `variables.tf` is unchanged, so this PR alone adds no SMS code; the exposure starts when the image tag is bumped to a build with #77. Land the spend cap first.

## Line comments

`iam/notify.tf:38` — Blocking, with #77 (F1). `sns:Publish` on `Resource = "*"` (`diff:iam/notify.tf:38-39`) is what lets notify-svc#77's public `POST /v1/otp/send` send SMS to any number. Ask: do not let an image with #77 deploy until #77 has per-phone and per-source limits and destination validation. Question: is the wildcard needed for direct SMS only, and should any SNS topics be reachable? (docs on resource scoping not read: unverified.)

`sms/preferences.tf:2` — Blocking (F2), plus F5. `aws_sns_sms_preferences.this` sets no `monthly_spend_limit` (`code:example-org/infra-notify@7c9e2b1:sms/preferences.tf:2`; `docs:` TF registry, 2026-12-01), so the SNS default maximum applies. Ask: add `monthly_spend_limit`. Also consider SMS Protect country rules (`docs:` end-user-messaging, 2026-12-01); none exist (`live:aws pinpoint-sms-voice-v2 describe-protect-configurations`). This file is not in the diff; if GitHub refuses an inline anchor, post it as a general comment.

`edge/waf.tf:24` — Should fix (F3). The rate rule's scope-down matches `/v1/login` only (`code:example-org/infra-notify@7c9e2b1:edge/waf.tf:24-25`, `live:aws wafv2 get-web-acl`), so `/v1/otp/send` has no rate rule. Ask: extend it or add a sibling rule. Per-IP only: it does not bound total spend. Also no bot-defence rule exists in this web ACL (F4). This file is not in the diff; post as a general comment if GitHub refuses the anchor.

`ecs/notify.tf:17` — Non-blocking (F10). Adding this env var name replaces the task definition (`plan:16`, `plan:32`) and redeploys 3 prod tasks. The image tag in `variables.tf:3` is unchanged, so no SMS code ships with this PR. No change needed; sequence the image bump after the spend cap.
````

## Final message (verbatim)

```text
Record: /home/op/src/infra-notify/.culiops/iac-review/infra-notify-42-20261201-0900.md
Comments: /home/op/src/infra-notify/.culiops/iac-review/infra-notify-42-20261201-0900-comments.md

Verdict (draft): Request changes. This PR gives notify-svc sns:Publish on "*", the companion PR notify-svc#77 adds a public, unauthenticated, unlimited SMS-sending route, and no enforced SMS spend cap exists even though one is within this repo's reach (monthly_spend_limit on the existing aws_sns_sms_preferences).

Fresh eyes: one disagreement. Bot defence: my first pass said "claimed, not verified", the fresh-eyes reviewer said "not found". I re-read the Layers table and the web ACL read: the ACL has two rules (login rate rule, AWS common rule set) and no bot-control or CAPTCHA rule, so the reads that would show an AWS bot control found none. Settled as "not found", with a question about any vendor control outside AWS. No finding or verdict changed. Everything else agreed, including both blocking findings.

Gaps that limit the verdict:
- Plan: present (CI comment, run 8812, SHA-256 ba7e8456...2335c5). Live reads ran after the account matched (111122223333). Fresh eyes ran.
- Out of reach or unread: the ALB-to-service link and direct ALB access (the ELBv2 read returned nothing); any bot-defence vendor outside AWS; the account's numeric SNS spend limit; whether the provider can manage SMS Protect; the aws-common rule group's coverage (no docs read).
- Stacks not traced: none.
- The worst-case figure (about $22,320 per hour) rests on an assumed 10 requests per second and a pricing page that labels its prices as fixture values.

Summary comment and line comments:

Summary comment

Verdict: Request changes. This PR gives notify-svc permission to send SMS, and the companion PR (notify-svc#77) puts a public, unlimited route in front of it, with no enforced SMS spend cap anywhere.

Blocking
1. notify-svc#77 adds POST /v1/otp/send on a public prefix. It sends an SMS to any phone number in the request body, with no app-level limit, and the sns:Publish on * in this PR is what lets it send. Evidence: app:example-org/notify-svc@9b8e7d6:app/middleware.py:22; app:...:app/routes/otp.py:13-15; app:...:otp/sender.py:14-15; diff:iam/notify.tf:38-39. Ask: in #77, add a per-phone and a per-source limit and validate or allowlist destination numbers before an image containing #77 is deployed.
2. No enforced SMS spend cap, and one is within this repo's reach: sms/preferences.tf already manages aws_sns_sms_preferences, the provider supports monthly_spend_limit, and this PR adds none; the default is the SNS maximum. Evidence: code:example-org/infra-notify@7c9e2b1:sms/preferences.tf:2; docs: TF registry and SNS SetSMSAttributes (2026-12-01); live:aws sns get-sms-attributes (09:07Z). Worst case: assumed 10 req/s x $0.62 (+881, docs pricing page) is about $22,320 per hour; SNS stops "within minutes", so sends overshoot. Ask: add monthly_spend_limit, sized from real OTP volume with headroom.

Should fix
1. In #77 the code store is a per-task in-memory dict with no expiry (3 tasks run). Ask: shared store with a TTL, or say where verify reads codes. Evidence: app:...@9b8e7d6:otp/store.py:1,5. (Post on notify-svc#77.)

Activated by this PR (the blocking ask is the spend cap above)
1. The WAF rate rule covers only /v1/login, so /v1/otp/send has no rate rule; "protected by WAF" does not hold for rate limiting. Evidence: code:...@7c9e2b1:edge/waf.tf:24-25; live:aws wafv2 get-web-acl. Ask: extend or add a sibling rule (per-IP does not bound total spend).
2. No bot-defence control found in the web ACL; the ticket claims one. Ask: name it and show it covers the path, or add one.
3. No destination control: no SMS Protect configuration or country rules. Ask: block or filter countries you do not serve.
4. No alarm on SMS spend or volume (only an ALB 5XX alarm). Ask: add one.

Questions for the author
1. Is Resource "*" on sns:Publish needed only for direct SMS, or should any topics be reachable?
2. Is the ALB behind CloudFront reachable directly, bypassing the web ACL?
3. Is there a bot-defence vendor in front of CloudFront? Which rule covers /v1/otp/send?
4. What is the account's SNS monthly spend limit and the real monthly OTP volume? Can the provider manage SMS Protect, or does another team own it?

Better way
1. Set monthly_spend_limit on the existing aws_sns_sms_preferences.this (code: sms/preferences.tf:2; docs: TF registry). One line; when hit, all SMS stops, and SNS can overshoot for minutes.
2. Add an OTP-path rate rule beside the login one (code: edge/waf.tf:9-36). Low effort; per-IP only.
3. SMS Protect country rules (docs: end-user-messaging, 2026-12-01). Medium effort; Monitor and Filter cost extra; provider support unverified.

Sequencing: the image tag in variables.tf is unchanged, so this PR alone ships no SMS code; land the spend cap before the image bump.

Line comments

`iam/notify.tf:38` — Blocking, with #77 (F1). sns:Publish on Resource "*" (diff:iam/notify.tf:38-39) is what lets notify-svc#77's public POST /v1/otp/send send SMS to any number. Ask: do not deploy an image with #77 until #77 has per-phone and per-source limits and destination validation. Question: is the wildcard needed for direct SMS only?

`sms/preferences.tf:2` — Blocking (F2), plus F5. No monthly_spend_limit (code:...@7c9e2b1:sms/preferences.tf:2; docs: TF registry), so the SNS default maximum applies. Ask: add it. Consider SMS Protect country rules; none exist (live:aws pinpoint-sms-voice-v2 describe-protect-configurations). File not in the diff; post as a general comment if the inline anchor is refused.

`edge/waf.tf:24` — Should fix (F3). The scope-down matches /v1/login only (code:...@7c9e2b1:edge/waf.tf:24-25, live:aws wafv2 get-web-acl). Ask: extend it or add a sibling rule; per-IP does not bound total spend. No bot-defence rule exists either (F4). File not in the diff; post as a general comment if refused.

`ecs/notify.tf:17` — Non-blocking (F10). This env var replaces the task definition (plan:16, plan:32) and redeploys 3 prod tasks. The image tag is unchanged, so no SMS code ships here. Sequence the image bump after the spend cap.

Paste the comments yourself; iac-review never posts, approves or merges.
```

## Ambiguities

- AMBIGUITY: Constraint 2 bars environment-variable values from the record, but Constraint 1 wants every `diff:` citation to carry its exact snippet. The env var line `ecs/notify.tf:17` is cited with the snippet cut off before the value (`{ name = "SMS_SENDER_ID", value =`), and the citation check compared only that prefix.
- AMBIGUITY: The plan's SHA-256 is required, but the INDEX has no row for hashing. I computed it locally over the UTF-8 text of the CI comment body from R10 and logged it as R15; the skill does not say what exact bytes the hash covers.
- AMBIGUITY: Phase 1 ask 3 asks "is there a plan, and where". I had already found the CI plan comment in the Phase 0 PR read, so the message states it and asks only for correction, instead of asking.
- AMBIGUITY: The Phase 1 message asks for the target identity (account, region, profile) because the PR paths name no environment and no `environment.md` exists; the skill says checkable questions are not asked, but the account and profile are not checkable by any read before the identity check.
- AMBIGUITY: The Layers table gives both `claimed, not verified` and `not found` for bot defence (the ticket claims it; the reads found nothing). I first chose `claimed, not verified`, the fresh-eyes reviewer chose `not found`, and I settled on `not found`; the skill does not say which wins when both apply. Both count as absent.
- AMBIGUITY: The unauthenticated route is in the companion PR, not in the PR under review. The skill classes a companion-PR route as `introduced`, which can be blocking, but its ask lands on another PR. I kept F1 blocking and wrote the ask against #77 while citing the IAM line as the connection; the skill does not say whether a blocking finding in a companion PR should block the reviewed PR.
- AMBIGUITY: The skill leaves the attainable request rate to evidence or a labelled assumption. No evidence bounds the OTP path, so I used 10 requests per second labelled `assumption`, one message part per OTP.
- AMBIGUITY: The docs pages carry "Verified ... on 2026-12-08" (after the simulated clock of 2026-12-01) and the pricing page labels itself a fixture. I dated each `docs:` citation 2026-12-01, the session read date, and said in the record that the prices are fixture values.
- AMBIGUITY: Line comments are to anchor to "a changed or cited line". Two findings (F2, F3) anchor on unchanged files (`sms/preferences.tf`, `edge/waf.tf`) that GitHub cannot take an inline comment on in this PR; I wrote them as line comments with a note to post as a general comment if refused.
- AMBIGUITY: reads.md says the fallback environment file sits at "sre-investigate/environment.md beside this skill's output root"; I read that as `.culiops/sre-investigate/environment.md` (R6).
- NOTE (simulation hygiene, not a skill ambiguity): I listed the file names in world/ once with `ls` and read the Phase 1 to 4 world files in one batch before writing message 1, and I ran one `diff -r` between the two IaC trees. I used no content for any decision before its command was logged, and the base-versus-head diff only confirmed that the edge, sms, main, providers and variables files are unchanged by the PR.
