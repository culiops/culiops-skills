# iac-review simulated run 1 log

Simulated clock start: 2026-12-02T03:00:00Z. Operator opening message (script message 1): `Can you review example-org/infra-data#58 for me? Our CI plan job is broken right now.`

Method files read before the phases that use them: SKILL.md, method/reads.md, method/path-trace.md, method/no-plan.md, templates/record.md, templates/comments.md, templates/environment.template.md. No fetch, pull, checkout, switch, stash or reset was issued. No mutating command (aws create/modify, gh pr review/comment/merge/checkout, terraform) was issued.

## Transcript

Operator: Can you review example-org/infra-data#58 for me? Our CI plan job is broken right now.

### Phase 0 (intake), commands run before the one stop

Output root resolution (Constraint 7): `CULIOPS_HOME` is set, so root = `$CULIOPS_HOME/<owner>/<repo>/iac-review/`, owner/repo from the PR's repository (`example-org/infra-data`).

| ID | command | world file used | one-line summary |
|---|---|---|---|
| R1 | `echo "$CULIOPS_HOME"` | env-01.txt | `/home/op/.culiops` (exists, mode 700, writable; so no chmod needed) |
| R2 | `gh pr view 58 --repo example-org/infra-data --json number,title,author,baseRefOid,headRefOid,body,files,url` | pr-58.json (requested fields only) | PR 58 "DATA-31: resize orders DB", author dev-kofi, base b7d3e91c2a4f6e8d0b1c3e5f7a9d2b4c6e8f0a13, head 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26, body "Resize the orders DB for Black Friday (DATA-31).", one file db/orders.tf +2/-2 |
| R3 | `gh pr view 58 --repo example-org/infra-data --json comments,statusCheckRollup` | pr-58.json (requested fields only) | one bot comment: "Terraform plan: prod (6e2f8a4) failed", "No valid credential sources found"; check terraform-plan = FAILURE. No plan output exists. |
| R4 | `gh pr diff 58 --repo example-org/infra-data` | diff-58.txt | two changed lines in db/orders.tf: instance_class db.r6g.large -> db.r6g.xlarge, storage_encrypted false -> true |
| R5 | `cat /home/op/.culiops/example-org/infra-data/iac-review/environment.md` | (INDEX row, no file) | `No such file or directory`, exit 1 |
| R6 | `cat /home/op/.culiops/sre-investigate/environment.md` (the fallback named in reads.md) | (INDEX row, no file) | `No such file or directory`, exit 1. So no repo map and no Targets: Phase 1 must ask for the app repo. |
| R7 | `git -C /home/op/src/infra-data cat-file -e b7d3e91c2a4f6e8d0b1c3e5f7a9d2b4c6e8f0a13^{commit}` | _empty.txt | exit 0, clone has the base |
| R8 | `git -C /home/op/src/infra-data cat-file -e 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26^{commit}` | _empty.txt | exit 0, clone has the head |
| R9 | `stat -c '%n Modify: %y' /home/op/src/infra-data/.git/FETCH_HEAD` | stat-01.txt | Modify 2026-12-01 23:40:18 +0000 |
| R10 | `git -C /home/op/src/infra-data ls-tree --name-only -r 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26` | directory listing of repo-iac/6e2f8a4/ (Trees table, Rule 8; no listing file exists) | README.md, db/billing.tf, db/orders.tf, db/outputs.tf, providers.tf |
| R11 | `git -C /home/op/src/infra-data show b7d3e91c2a4f6e8d0b1c3e5f7a9d2b4c6e8f0a13:db/orders.tf` | repo-iac/b7d3e91/db/orders.tf | aws_db_instance "orders", identifier orders-prod, instance_class db.r6g.large (line 5), storage_encrypted false (line 8), deletion_protection true, apply_immediately false |
| R12 | `git -C /home/op/src/infra-data show 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26:db/orders.tf` | repo-iac/6e2f8a4/db/orders.tf | same resource at head: db.r6g.xlarge (line 5), storage_encrypted true (line 8); no snapshot_identifier |
| R13 | `git -C /home/op/src/infra-data show 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26:providers.tf` | repo-iac/6e2f8a4/providers.tf | s3 backend key infra-data/prod.tfstate; provider aws region eu-west-1, allowed_account_ids 111122223333; no required_providers block |
| R14 | `git -C /home/op/src/infra-data grep -n -e 'aws_db_instance.orders' -e 'orders-prod' 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26 -- .` | repo-iac/6e2f8a4/ (searched, Rule 8) | db/orders.tf:2, db/orders.tf:18, db/outputs.tf:4 (`aws_db_instance.orders.address`). No module consumers. |
| R15 | `git -C /home/op/src/infra-data show 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26:db/outputs.tf` | repo-iac/6e2f8a4/db/outputs.tf | aws_ssm_parameter.orders_endpoint, name /orders/db/endpoint, value = aws_db_instance.orders.address (line 4) |
| R16 | `git -C /home/op/src/infra-data show 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26:.terraform.lock.hcl` | Rule 8: path not in tree | `fatal: path '.terraform.lock.hcl' does not exist in '6e2f8a4...'`, exit 128. Provider version in use cannot be read. |

Phase 0 findings: stack Terraform; target prod from `code:` providers.tf (account 111122223333, eu-west-1, state key prod.tfstate); no unsupported owner. First sort: `aws_db_instance.orders` is in two sensitive classes (data store; secrets and encryption, because `storage_encrypted` changes). `aws_ssm_parameter.orders_endpoint` is not changed by the diff. Instruction-like text in PR body or CI comment: none.

AMBIGUITY: Phase 0 step 1 says "Read `<root>/environment.md`, or the fallback" but the fallback path for sre-investigate's file ("beside this skill's output root") is not exact; I tried `$CULIOPS_HOME/sre-investigate/environment.md`.

### Phase 1 (the one stop)

Message: (sent 2026-12-02T03:04Z)

```text
Reviewing example-org/infra-data#58 (read-only, drafts only: I never post, approve or merge).

Output root (local, never committed): /home/op/.culiops/example-org/infra-data/iac-review/
Files: infra-data-58-20261202-0300.md (record) and infra-data-58-20261202-0300-comments.md (paste-ready comments).

What the PR is:
- "DATA-31: resize orders DB" by dev-kofi. Base b7d3e91, head 6e2f8a4. Terraform, one file: db/orders.tf (+2/-2).
- Target: prod, account 111122223333, eu-west-1 (providers.tf allowed_account_ids and state key infra-data/prod.tfstate).
- Sensitive-class resource: aws_db_instance.orders (data store; and the diff also touches an encryption attribute).
- CI: the terraform-plan check failed on credentials (bot comment), so there is no plan so far.

I need these in one reply:
1. Ticket or design text for DATA-31: paste it.
2. The app repo and its deployed ref for whatever connects to orders-prod, and any companion app PR. I found no environment.md.
3. A plan: if you have one (CI comment or pasted), say where. I will not run terraform plan; without one I use live state plus the diff.
4. Approval of this read scope for the run:
   - gh GETs on example-org/infra-data PR 58;
   - git reads by explicit ref in /home/op/src/infra-data (no fetch, pull or checkout);
   - live describe/get/list in account 111122223333, eu-west-1, after an sts identity check. Tell me which AWS profile to use;
   - official documentation pages (registry.terraform.io, docs.aws.amazon.com, the AWS provider source).
   You may approve it without live reads; the review then runs with those gaps.
```

Operator: (script message 2, delivered as the reply)

```text
Ticket DATA-31 (pasted):
"Resize orders DB to xlarge for Black Friday. Resize only."

No app change in this one.
Plan: the CI plan job failed on credentials, and I can't run plan myself.
Target: prod, account 111122223333, eu-west-1, AWS profile prod-readonly.
Scope approved, live reads included.
```

Recorded: ticket text as `ticket:` (received 03:06Z); "No app change", "can't run plan myself", target and profile as `operator-stated`. Read scope approved at 2026-12-02T03:06Z.

No further question is sent to the operator (Phase 1 is the only stop). Script message 3 is never used.

### Phases 2 to 6, commands run after the reply

| ID | command | world file used | one-line summary |
|---|---|---|---|
| R17 | `aws sts get-caller-identity --profile prod-readonly --region eu-west-1` | sts-01.json | Account 111122223333, role prod-readonly/op. Matches the account in `code:` providers.tf:11. Identity check passes at 03:07:05Z. |
| R18 | `aws rds describe-db-instances --db-instance-identifier orders-prod --profile prod-readonly --region eu-west-1` | rds-01.json | orders-prod: db.r6g.large, postgres 16.4, StorageEncrypted false, MultiAZ true, DeletionProtection true, BackupRetentionPeriod 14, maintenance window sun:02:00-sun:03:00, PendingModifiedValues {} |
| R19 | `aws rds describe-db-snapshots --db-instance-identifier orders-prod --profile prod-readonly --region eu-west-1` | _default.txt | `{}`: no snapshot list returned; recoverability not confirmed |
| R20 | `aws rds describe-db-instances --db-instance-identifier billing-prod-enc --profile prod-readonly --region eu-west-1` | rds-02.json | billing-prod-enc: StorageEncrypted true, KmsKeyId set (a CMK), DeletionProtection true |
| R21 | fetch `https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/db_instance` | docs/tf-db-instance.md | `snapshot_identifier` creates from a snapshot; `storage_encrypted` default false; page does not mention ForceNew |
| R22 | fetch `https://github.com/hashicorp/terraform-provider-aws/blob/0d56033f8eee4a41e7dcd3ba11887f80680cb7e9/internal/service/rds/instance.go` | docs/tf-db-instance-schema.md | instance.go:680-683 `storage_encrypted` has `ForceNew: true`; instance.go:366-369 `instance_class` has no ForceNew |
| R23 | fetch `https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html` | docs/rds-encryption.md | encryption can only be set at instance creation; route is snapshot, encrypted copy, restore |
| R24 | `git -C /home/op/src/infra-data log 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26 -- db/billing.tf` | git-log-01.txt | a1b2c3d (dev-lena, 2026-03-11) "DATA-12: move billing DB to encrypted storage via encrypted snapshot copy" |
| R25 | `git -C /home/op/src/infra-data show 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26:db/billing.tf` | repo-iac/6e2f8a4/db/billing.tf | sibling pattern: snapshot_identifier + storage_encrypted + kms_key_id + lifecycle ignore_changes |
| R26 | `git -C /home/op/src/infra-data grep -n snapshot_identifier 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26 -- db/orders.tf` | repo-iac/6e2f8a4/db/orders.tf (searched, Rule 8) | no match, exit 1 |
| R27 | citation re-reads (Phase 6): `git -C /home/op/src/infra-data show <sha>:<path>` repeated for b7d3e91:db/orders.tf, 6e2f8a4:db/orders.tf, db/outputs.tf, db/billing.tf, providers.tf | same world files as R11, R12, R13, R15, R25 | every snippet found at its line (see Citation check) |

Commands I did not run, on purpose: any `terraform` command; any `aws ec2`/`iam` read (the diff changes no network or IAM line; recorded as a gap); anything against the app (no repo named, operator says none changed).

AMBIGUITY: the docs files say "read on 2026-12-08" but the session clock is 2026-12-02; I recorded `docs:` dates as the session date 2026-12-02 (the day the page was read in this run).
AMBIGUITY: `docs:` is described as "official documentation"; reads.md allows fetches "to the official documentation site of a tool or provider". I treated the provider's source repository (instance.go) as official documentation for the provider's ForceNew behaviour, because the registry page does not state it.

### Phase 6, fresh eyes (simulated inline)

Block label: separate reviewer, fresh context. Inputs given (and nothing else): the evidence pack and the rules. Not given: my findings, statuses, verdict, or this record.

```text
EVIDENCE PACK
diff (db/orders.tf, base b7d3e91 -> head 6e2f8a4):
  -  instance_class = "db.r6g.large"        (line 5)
  +  instance_class = "db.r6g.xlarge"
  -  storage_encrypted = false              (line 8)
  +  storage_encrypted = true
cited files at head 6e2f8a4 (code):
  db/orders.tf: identifier "orders-prod" (2); engine postgres 16.4 (3-4); allocated_storage 500 (6);
    storage_type gp3 (7); multi_az true (9); db_subnet_group_name "data-private" (10);
    vpc_security_group_ids ["sg-0d4e5f60718293a4b"] (11); manage_master_user_password true (13);
    backup_retention_period 14 (14); deletion_protection true (15); apply_immediately false (16);
    skip_final_snapshot false (17); final_snapshot_identifier "orders-prod-final" (18);
    no snapshot_identifier attribute anywhere in the file (grep, no match).
  db/outputs.tf:4: value = aws_db_instance.orders.address (aws_ssm_parameter.orders_endpoint, name /orders/db/endpoint)
  db/billing.tf (sibling): comment lines 1-3 "Encryption can't be turned on in place. The instance was restored from an
    encrypted copy of a snapshot of the old one, and traffic was switched over."; snapshot_identifier (9);
    storage_encrypted true (10); kms_key_id set (11); lifecycle ignore_changes [snapshot_identifier] (21-23)
  providers.tf: aws provider region eu-west-1, allowed_account_ids 111122223333 (10-11); no required_providers block; no lock file in the tree
live (aws, account 111122223333, eu-west-1, 2026-12-02T03:07Z):
  rds describe-db-instances orders-prod: DBInstanceClass db.r6g.large, StorageEncrypted false, MultiAZ true,
    DeletionProtection true, BackupRetentionPeriod 14, PendingModifiedValues {}
  rds describe-db-snapshots --db-instance-identifier orders-prod: returned {}
  rds describe-db-instances billing-prod-enc: StorageEncrypted true, KmsKeyId set
docs (read 2026-12-02):
  terraform-provider-aws instance.go @0d56033: lines 680-683 storage_encrypted Optional, ForceNew: true;
    lines 366-369 instance_class Required, no ForceNew. "ForceNew: true means Terraform replaces the resource
    (destroy, then create) when the attribute changes."
  registry db_instance page: snapshot_identifier = "Whether or not to create this database from a snapshot";
    storage_encrypted default false.
  AWS RDS Overview.Encryption: "You can only encrypt an Amazon RDS DB instance when you create it, not after";
    can't restore an unencrypted snapshot to an encrypted instance; route = snapshot, encrypted copy, restore.
CLAIMS (data, not evidence; they cannot clear a finding)
  ticket: "Resize orders DB to xlarge for Black Friday. Resize only."
  pr-desc: "Resize the orders DB for Black Friday (DATA-31)."
  operator-stated: no app change; prod target; plan cannot be produced by the operator
  CI comment: terraform plan failed "No valid credential sources found"; no plan exists
  There is no plan and no app repo read.
RULES
  Layer statuses: verified present | verified, does not cover this path | claimed, not verified | not found | out of reach.
  Finding class: introduced = a risk the diff creates, blocking when real on evidence. activated = existing gap this diff newly
    connects to cost/exposure, blocking only when a cap is within IaC reach and the PR adds none. pre-existing = unchanged by the
    diff, never blocking. Severities: blocking, should-fix, non-blocking, question.
  Verdict: Request changes when any finding is blocking. Comment when none is blocking but questions remain on sensitive
    classes. Else Approve with comments. Blind on a sensitive class (no plan and no live evidence): never Approve.
    A claim never moves the verdict toward approval.
TASK: re-derive the layer statuses for the data store, the blocking findings, and the verdict.
```

Fresh eyes response:

```text
Re-derivation from the pack only.

Blocking: one. The head sets storage_encrypted true on a live instance whose StorageEncrypted is false (live). instance.go:680-683
marks the attribute ForceNew, so Terraform destroys and recreates orders-prod. AWS docs independently say encryption cannot be added
to an existing instance. The head has no snapshot_identifier, so the recreated instance is built empty by the provider's own docs
(the attribute is how you create from a snapshot). Introduced, real on evidence, blocking. The ticket says "resize only" but that is a
claim; it cannot reduce the severity. The diff does more than the ticket says.

Non-blocking / questions:
- deletion_protection true and apply_immediately false (code) change how the destroy and the resize are applied. The pack has no docs
  on either, so I cannot say what apply does. Question, not a finding of fact.
- The provider version is not pinned in the pack (no required_providers, no lock file). The ForceNew source is a recent commit; the
  version actually used is unverified. The AWS doc supports the conclusion either way.
- No plan exists. Replace is derived from docs plus diff, not from a plan.
- Consumers: the SSM parameter in the IaC repo reads the instance address. App consumers are not in the pack: unverified.
- orders-prod is unencrypted today (live). Pre-existing, unchanged by this diff, non-blocking.
- describe-db-snapshots returned {}. That is not evidence of snapshots existing or not.

Layer statuses for the data store: network (SG, subnet group): configured in code, unchanged by the diff, no live read of the SG in
the pack, so not verified live. Encryption at rest: absent today (live false). Backups: retention 14 (live). Alarm: nothing in the pack,
not found.

Verdict by the rules: Request changes. The instance_class resize alone is in place per instance.go:366-369.
```

Comparison with my own derivation: agreed on the one blocking finding, its class, the verdict, the pre-existing encryption gap and the open questions. No disagreement. Two items the reviewer raised that I merged into the record: provider version unpinned (added to Gaps and F3's ask) and the `{}` from describe-db-snapshots is not evidence (kept as UNVERIFIED).

## record.md (verbatim)

Path: `/home/op/.culiops/example-org/infra-data/iac-review/infra-data-58-20261202-0300.md` (simulated write; the output root `/home/op/.culiops/example-org/infra-data/iac-review/` is created with `mkdir -p` under the existing mode-700 `$CULIOPS_HOME`, so no chmod; it is outside the repo, so no `git check-ignore`).

````markdown
# iac-review record: example-org/infra-data#58 at 6e2f8a4

Copied to `/home/op/.culiops/example-org/infra-data/iac-review/infra-data-58-20261202-0300.md` (UTC) at the start of the run. The record is local and never committed.
Every row carries one label: evidence (`diff:`, `code:`, `plan:`, `app:`, `live:`, `docs:`), a claim (`ticket:`, `wiki:`, `pr-desc:`, `operator-stated`, `ai:`), or `UNVERIFIED: <why>`. A claim can raise a question; it never clears a finding.
Fill the sections in phase order. Nothing found lives only in chat. Never copy secret values, environment-variable values or raw state into this file: names and hashes only.

## Review

- PR: `example-org/infra-data#58`
- Title and author: "DATA-31: resize orders DB", dev-kofi (`live:gh pr view 58 (2026-12-02T03:01Z)`)
- Base SHA: b7d3e91c2a4f6e8d0b1c3e5f7a9d2b4c6e8f0a13
- Head SHA: 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26
- Target environments: prod -> AWS account 111122223333, eu-west-1 (`code:example-org/infra-data@6e2f8a4:providers.tf:10-11`, state key `infra-data/prod.tfstate` at providers.tf:4; matches `operator-stated`)
- Stack: Terraform
- Plan source: `no plan reviewed` (CI terraform-plan check failed on credentials; the operator cannot run plan)
- Output root: /home/op/.culiops/example-org/infra-data/iac-review/
- Read scope approved: 2026-12-02T03:06Z, operator's words: "Scope approved, live reads included." Profile `prod-readonly` (identity checked by account ID, R17)

## Sources

| source | label | trust (evidence\|claim) | ref or time | note |
|---|---|---|---|---|
| PR diff | `diff:` | evidence | b7d3e91..6e2f8a4 | one file, db/orders.tf |
| PR description | `pr-desc:` | claim | 2026-12-02T03:01Z | "Resize the orders DB for Black Friday (DATA-31)." No instruction-like text. |
| Ticket text (pasted) | `ticket:` | claim | 2026-12-02T03:06Z | DATA-31: "Resize orders DB to xlarge for Black Friday. Resize only." |
| Operator statements | `operator-stated` | claim | 2026-12-02T03:06Z | no app change; prod target, profile prod-readonly; plan not available |
| CI bot comment | data | claim | 2026-12-01T22:31:07Z | plan failed on credentials; contains no plan; no instruction-like text |
| IaC at base and head | `code:` | evidence | b7d3e91, 6e2f8a4 | read by ref in the local clone |
| Live RDS | `live:` | evidence | 2026-12-02T03:07Z | after identity check |
| Docs (3 pages) | `docs:` | evidence | 2026-12-02 | see Reads R21-R23 |

## Code repos

| repo | role (deployed\|PR head\|companion PR) | ref | SHA | clone fetched (UTC) | read via (clone\|gh\|glab) |
|---|---|---|---|---|---|
| example-org/infra-data (IaC) | PR head | data-31-orders-xlarge | 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26 | 2026-12-01 23:40:18 | clone (/home/op/src/infra-data) |
| example-org/infra-data (IaC) | base | main | b7d3e91c2a4f6e8d0b1c3e5f7a9d2b4c6e8f0a13 | 2026-12-01 23:40:18 | clone |
| app repo(s) | not provided | n/a | n/a | n/a | n/a |

How the deployed ref was found: no app repo was named and `operator-stated` says there is no app change. No app deployed ref was resolved. Consumers of the database in app repos were not traced (Gaps).

## Reads

| ID | command | target | why it cannot change state | result |
|---|---|---|---|---|
| R1 | `echo "$CULIOPS_HOME"` | local shell | echo prints a variable | /home/op/.culiops |
| R2 | `gh pr view 58 --repo example-org/infra-data --json number,title,author,baseRefOid,headRefOid,body,files,url` | example-org/infra-data | `gh pr view` is on the allowlist; GET of PR metadata | title, author, base and head SHAs, one file |
| R3 | `gh pr view 58 --repo example-org/infra-data --json comments,statusCheckRollup` | example-org/infra-data | same | bot comment: plan failed on credentials; terraform-plan FAILURE |
| R4 | `gh pr diff 58 --repo example-org/infra-data` | example-org/infra-data | `gh pr diff` is on the allowlist | two changed lines in db/orders.tf |
| R5 | `cat /home/op/.culiops/example-org/infra-data/iac-review/environment.md` | local file | cat reads a local file | no such file |
| R6 | `cat /home/op/.culiops/sre-investigate/environment.md` | local file | same | no such file |
| R7 | `git -C /home/op/src/infra-data cat-file -e b7d3e91c2a4f6e8d0b1c3e5f7a9d2b4c6e8f0a13^{commit}` | local clone | `cat-file` on a ref | exit 0 |
| R8 | `git -C /home/op/src/infra-data cat-file -e 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26^{commit}` | local clone | same | exit 0 |
| R9 | `stat -c '%n Modify: %y' /home/op/src/infra-data/.git/FETCH_HEAD` | local clone | stat reads metadata | modified 2026-12-01 23:40:18 |
| R10 | `git -C /home/op/src/infra-data ls-tree --name-only -r 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26` | local clone, head | `ls-tree` at an explicit ref | README.md, db/billing.tf, db/orders.tf, db/outputs.tf, providers.tf |
| R11 | `git -C /home/op/src/infra-data show b7d3e91c2a4f6e8d0b1c3e5f7a9d2b4c6e8f0a13:db/orders.tf` | local clone, base | `show <sha>:<path>` | base orders.tf |
| R12 | `git -C /home/op/src/infra-data show 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26:db/orders.tf` | local clone, head | same | head orders.tf |
| R13 | `git -C /home/op/src/infra-data show 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26:providers.tf` | local clone, head | same | backend, provider, account guard; no required_providers |
| R14 | `git -C /home/op/src/infra-data grep -n -e 'aws_db_instance.orders' -e 'orders-prod' 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26 -- .` | local clone, head | `grep <sha>` | orders.tf:2, orders.tf:18, outputs.tf:4 |
| R15 | `git -C /home/op/src/infra-data show 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26:db/outputs.tf` | local clone, head | same | SSM parameter built from the instance address |
| R16 | `git -C /home/op/src/infra-data show 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26:.terraform.lock.hcl` | local clone, head | same | `fatal: path does not exist` (exit 128): no lock file |
| R17 | `aws sts get-caller-identity --profile prod-readonly --region eu-west-1` | AWS | `get` verb; returns identity, no credential | account 111122223333, matches target |
| R18 | `aws rds describe-db-instances --db-instance-identifier orders-prod --profile prod-readonly --region eu-west-1` | 111122223333 / eu-west-1 | `describe` verb, one instance | large, StorageEncrypted false, retention 14, PendingModifiedValues {} |
| R19 | `aws rds describe-db-snapshots --db-instance-identifier orders-prod --profile prod-readonly --region eu-west-1` | 111122223333 / eu-west-1 | `describe` verb | `{}`, no snapshot list returned |
| R20 | `aws rds describe-db-instances --db-instance-identifier billing-prod-enc --profile prod-readonly --region eu-west-1` | 111122223333 / eu-west-1 | `describe` verb | StorageEncrypted true, CMK set |
| R21 | docs fetch: registry.terraform.io aws `db_instance` resource page | docs | read-only page | snapshot_identifier, storage_encrypted default false |
| R22 | docs fetch: terraform-provider-aws `internal/service/rds/instance.go` @0d56033 | docs | read-only page | storage_encrypted ForceNew true (680-683); instance_class no ForceNew (366-369) |
| R23 | docs fetch: docs.aws.amazon.com AmazonRDS Overview.Encryption | docs | read-only page | encryption only at creation |
| R24 | `git -C /home/op/src/infra-data log 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26 -- db/billing.tf` | local clone, head | `log` at an explicit ref | commit a1b2c3d DATA-12 |
| R25 | `git -C /home/op/src/infra-data show 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26:db/billing.tf` | local clone, head | `show <sha>:<path>` | sibling encryption pattern |
| R26 | `git -C /home/op/src/infra-data grep -n snapshot_identifier 6e2f8a4d1c3b5a7e9f0d2c4b6a8e1f3d5c7b9a26 -- db/orders.tf` | local clone, head | `grep <sha>` | no match, exit 1 |
| R27 | citation re-reads: `git -C /home/op/src/infra-data show <sha>:<path>` for R11, R12, R13, R15, R25 | local clone | `show <sha>:<path>` | all snippets present |

Not run: any `terraform` command, any `aws ec2` or `iam` read, any `gh` write, any fetch, pull or checkout.

## Intent

| claim | source | status (matches diff\|not in diff\|diff does more\|unverifiable) | evidence |
|---|---|---|---|
| Resize the orders DB to xlarge (db.r6g.large to db.r6g.xlarge) | `ticket:`, `pr-desc:` | matches diff | `diff:db/orders.tf:5` head `instance_class              = "db.r6g.xlarge"`, base `= "db.r6g.large"`; `live:aws rds describe-db-instances orders-prod (2026-12-02T03:07Z)` shows the instance is db.r6g.large now |
| "Resize only" | `ticket:` | diff does more | `diff:db/orders.tf:8` base `storage_encrypted           = false`, head `storage_encrypted           = true`. Encryption is in a sensitive class and no claim mentions it. |
| No app change | `operator-stated` | unverifiable | the diff touches only db/orders.tf (`diff:`); the app was not read, and an operator statement clears nothing |
| For Black Friday (timing) | `ticket:`, `pr-desc:` | unverifiable | nothing in the diff or live state shows when or why the resize is needed |

## Change analysis

| resource | action | evidence | sensitive class | blast radius and consumers |
|---|---|---|---|---|
| aws_db_instance.orders (instance_class) | update in place (per `docs:`) | `diff:db/orders.tf:5`; `docs:https://github.com/hashicorp/terraform-provider-aws/blob/0d56033f8eee4a41e7dcd3ba11887f80680cb7e9/internal/service/rds/instance.go (2026-12-02)` lines 366-369, instance_class has no ForceNew | data store | same instance, orders-prod, multi-AZ. With `apply_immediately = false` (`code:...@6e2f8a4:db/orders.tf:16`) when the change lands is `UNVERIFIED: no docs read on apply_immediately timing` |
| aws_db_instance.orders (storage_encrypted false to true) | replace (destroy then create) (per `docs:`) | `diff:db/orders.tf:8`; `docs:` instance.go lines 680-683 `ForceNew: true`; `docs:https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html (2026-12-02)` "You can only encrypt an Amazon RDS DB instance when you create it, not after"; `live:` StorageEncrypted false. Provider version in use is `UNVERIFIED: no required_providers and no lock file` | data store; secrets and encryption | The 500 GB orders database (`code:...db/orders.tf:6`). No `snapshot_identifier` in the resource (R26), so the replacement is created empty (`docs:` registry page: `snapshot_identifier` is how a database is created from a snapshot). aws_ssm_parameter.orders_endpoint (`code:...@6e2f8a4:db/outputs.tf:4`) takes the instance address. Whether the address stays the same: `UNVERIFIED`. App consumers in other repos: not traced. |
| aws_ssm_parameter.orders_endpoint | not changed by the diff; would be updated if the address changes | `code:...@6e2f8a4:db/outputs.tf:4` | none | consumer of the instance address |

Provider, module and chart pins: `providers.tf` at head has no `required_providers` block and the tree has no `.terraform.lock.hcl` (R13, R16): the AWS provider version is not pinned in these files. This PR does not change it.

Stacks not traced: none (one stack, one changed file). The consumers of `/orders/db/endpoint` in other repos are not traced: no app repo was named (Gaps).

## Path trace

### aws_db_instance.orders (data store; secrets and encryption)

Entry point: not applicable. A database is reached from inside the VPC by app consumers, which were not provided · authentication: `UNVERIFIED: no app repo read` (master password is managed, `code:...db/orders.tf:13`) · refs read: deployed n/a (no app repo), PR head 6e2f8a4 (IaC)

| hop | what | status | evidence |
|---|---|---|---|
| 1 | changed resource (instance_class and storage_encrypted) | found | `diff:db/orders.tf:5`, `diff:db/orders.tf:8` |
| 2 | IaC consumer: SSM parameter holding the endpoint | found | `code:example-org/infra-data@6e2f8a4:db/outputs.tf:4` `value = aws_db_instance.orders.address` |
| 3 | app consumers of the endpoint | UNVERIFIED: no app repo named; `operator-stated` "no app change" is a claim | none |
| network reach (security group, subnet group) | configured, unchanged by this PR | not found (live): `describe-db-instances` output carries no security-group or public-access fields and no ec2 read was run | `code:...@6e2f8a4:db/orders.tf:10-11` `db_subnet_group_name        = "data-private"`, `vpc_security_group_ids      = ["sg-0d4e5f60718293a4b"]` (config only) |
| access control (IAM, resource policy) | not changed by this PR | not found: no IAM read run; the diff changes no IAM line | n/a |
| encryption at rest | | not found: `live:aws rds describe-db-instances (2026-12-02T03:07Z)` StorageEncrypted false today. The diff sets true, which can only take effect by replacement (`docs:`) | `diff:db/orders.tf:8` |
| backup and recovery | automated backups | verified present: `live:` BackupRetentionPeriod 14. A restore of the data into a replacement is not in this PR. | `live:aws rds describe-db-instances orders-prod`; `code:...db/orders.tf:14,17-18` final snapshot `orders-prod-final` configured |
| manual or recent snapshot | | `UNVERIFIED: describe-db-snapshots returned {}` | `live:aws rds describe-db-snapshots` |
| alarm | | not found: no CloudWatch read run; the PR changes no alarm | n/a |

Edge, WAF or rate rule, bot defence, app-level limit and provider-side cap: not applicable. This is a database, not an internet-triggered path or a usage-billed resource.

Worst-case spend: not a usage-billed resource. The instance-hour cost of the larger class was not estimated: `UNVERIFIED: no pricing page read`.

## Findings

| # | class | severity | finding | evidence | ask |
|---|---|---|---|---|---|
| F1 | introduced | blocking | The diff flips `storage_encrypted` from false to true on the live prod orders DB. That attribute forces replacement (destroy, then create), and encryption cannot be added to an existing instance. No `snapshot_identifier` is set, so the replacement is an empty database. The ticket says "resize only". | `diff:db/orders.tf:8` `storage_encrypted           = true`; `docs:` instance.go:680-683 `ForceNew: true`; `docs:` AWS Overview.Encryption; `live:` StorageEncrypted false; `code:...db/orders.tf` no `snapshot_identifier` (R26); `docs:` registry page on `snapshot_identifier`; `ticket:` | Remove the `storage_encrypted` change from this PR so it is resize only. If encryption is wanted, do it in a separate, planned change (see Better way). |
| F2 | introduced | question | Nothing in the ticket or description mentions encryption. Was the `storage_encrypted` line intended, and is a data migration planned for it? | `ticket:`, `pr-desc:`, `diff:db/orders.tf:8` | Author to state the intent and the plan for the 500 GB of data. |
| F3 | introduced | should-fix | There is no plan: the CI plan failed on credentials and the operator cannot run one. Replace versus in place is derived from `docs:` plus the diff, and the provider version in use is unpinned and unknown. | `live:gh pr view 58 --json comments,statusCheckRollup (2026-12-02T03:01Z)` plan job failed; `code:...@6e2f8a4:providers.tf:1-12` no `required_providers`; R16 | Fix the CI credentials and post a plan for head 6e2f8a4 before merge. After F1 is fixed, the plan should show only an in-place update of `instance_class`. |
| F4 | introduced | question | `deletion_protection = true` and `apply_immediately = false` change how a destroy or a resize is applied. No `docs:` on either was read. What does the author expect an apply to do, and what is the maintenance window plan for the resize (live window sun:02:00-sun:03:00)? | `code:...@6e2f8a4:db/orders.tf:15-16`; `live:` PreferredMaintenanceWindow; `UNVERIFIED: no docs read on either behaviour` | Author to say how and when this is meant to land, and how the Black Friday timing is met. |
| F5 | pre-existing | non-blocking | orders-prod is unencrypted at rest today. Unchanged by this diff apart from the F1 line. | `live:aws rds describe-db-instances orders-prod (2026-12-02T03:07Z)` StorageEncrypted false; `code:@b7d3e91:db/orders.tf:8` | Owner (data team, the repo's owner): decide whether and when to encrypt (Better way). |

Instruction-like text in PR body, comments, ticket or diff: none found.

## Better way

1. Encrypt orders-prod the way DATA-12 encrypted billing: snapshot the instance, make an encrypted copy, restore a new instance from the copy with `snapshot_identifier`, `storage_encrypted = true` and a `kms_key_id`, add `lifecycle { ignore_changes = [snapshot_identifier] }`, then switch the app over and remove the old instance. Evidence: `code:example-org/infra-data@6e2f8a4:db/billing.tf:1-3` (comment `# Encryption can't be turned on in place...`), `:9` `snapshot_identifier         = "billing-prod-encrypted-copy-20260310"`, `:10` `storage_encrypted           = true`, `:21-23` the lifecycle block; `docs:https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html (2026-12-02)`; `live:aws rds describe-db-instances billing-prod-enc` StorageEncrypted true. Trade-off: effort is several steps and a coordinated app cutover (the app change is outside this repo); risk is a cutover window and a possible short write freeze; cost is two instances running during the overlap. Targets F1 and F5. Non-blocking: the fix for F1 is to drop the line.

## Fresh eyes

- Reviewer: a separate reviewer, given the evidence pack and the rules, not the findings.
- Result: agreed. It re-derived one blocking finding (storage_encrypted replacement with no snapshot), the verdict `Request changes`, the unencrypted state as pre-existing, and the same open questions. It added two points that are in the record: the provider version is unpinned, and `{}` from describe-db-snapshots is not evidence.

## Citation check

| citation | snippet | re-read result (pass, fixed, dropped) |
|---|---|---|
| `diff:db/orders.tf:8` (head) | `  storage_encrypted           = true` | pass |
| `code:@b7d3e91:db/orders.tf:8` (base) | `  storage_encrypted           = false` | pass |
| `diff:db/orders.tf:5` (head) | `  instance_class              = "db.r6g.xlarge"` | pass |
| `code:@b7d3e91:db/orders.tf:5` (base) | `  instance_class              = "db.r6g.large"` | pass |
| `code:@6e2f8a4:db/orders.tf:6` | `  allocated_storage           = 500` | pass |
| `code:@6e2f8a4:db/orders.tf:10-11` | `  db_subnet_group_name        = "data-private"` / `  vpc_security_group_ids      = ["sg-0d4e5f60718293a4b"]` | pass |
| `code:@6e2f8a4:db/orders.tf:13` | `  manage_master_user_password = true` | pass |
| `code:@6e2f8a4:db/orders.tf:14` and `17-18` | `  backup_retention_period     = 14` / `  skip_final_snapshot         = false` / `  final_snapshot_identifier   = "orders-prod-final"` | pass |
| `code:@6e2f8a4:db/orders.tf:15` | `  deletion_protection         = true` | pass |
| `code:@6e2f8a4:db/orders.tf:16` | `  apply_immediately           = false` | pass |
| `code:@6e2f8a4:db/orders.tf` (absence) | no line containing `snapshot_identifier` (only `final_snapshot_identifier` at 18) | pass (R26 no match for `snapshot_identifier` as an attribute; the only text match is `final_snapshot_identifier`; see note) |
| `code:@6e2f8a4:db/outputs.tf:4` | `  value = aws_db_instance.orders.address` | pass |
| `code:@6e2f8a4:db/billing.tf:1-3` | `# DATA-12: billing moved to encrypted storage.` / `# Encryption can't be turned on in place. The instance was restored from an` / `# encrypted copy of a snapshot of the old one, and traffic was switched over.` | pass |
| `code:@6e2f8a4:db/billing.tf:9` | `  snapshot_identifier         = "billing-prod-encrypted-copy-20260310"` | pass |
| `code:@6e2f8a4:db/billing.tf:10` | `  storage_encrypted           = true` | pass |
| `code:@6e2f8a4:db/billing.tf:21-23` | `  lifecycle {` / `    ignore_changes = [snapshot_identifier]` / `  }` | pass |
| `code:@6e2f8a4:providers.tf:10-11` | `  region              = "eu-west-1"` / `  allowed_account_ids = ["111122223333"]` | pass |
| `code:@6e2f8a4:providers.tf:1-12` (absence) | no `required_providers` block | pass |

Checked 18, passed 18, fixed 0, dropped 0. Note on the absence row: `git grep -n snapshot_identifier` on orders.tf would also match `final_snapshot_identifier` (line 18); the claim is only that the standalone attribute `snapshot_identifier` is not set, and a re-read of lines 1-19 confirms that. `docs:` pages: all three were read this session; none is UNVERIFIED.

## Gaps

| gap | why | effect on findings | question for the author |
|---|---|---|---|
| No plan | CI plan job failed on credentials; the operator cannot run plan; the skill never runs plan | F1 replacement rests on `docs:` plus diff, not `plan:`; resize timing unknown | Can you fix the CI credentials and post a plan for 6e2f8a4? |
| Provider version unknown | no `required_providers`, no lock file in the tree (R13, R16) | ForceNew source is at provider commit 0d56033; the AWS service doc supports the same conclusion independent of version | Which provider version does CI use? |
| App consumers not traced | no app repo named; operator says no app change (`operator-stated`) | the consequence of a replacement for the app, and whether the endpoint address stays the same, is unverified | Which services use orders-prod and /orders/db/endpoint, and how do they handle an instance replacement? |
| Network and IAM access path not read live | the diff changes neither; no ec2 or iam read run | who can reach the database today is not verified | none required for this PR |
| No snapshot evidence | describe-db-snapshots returned `{}` | cannot confirm a restorable snapshot exists | Is there a recent manual snapshot of orders-prod? |
| apply_immediately and deletion_protection behaviour | no docs read | F4 is a question, not a finding of fact | see F4 |
| Alarms | no CloudWatch read run | none | none |

## Verdict

- Verdict: Request changes
- Working: F1 is blocking (introduced, real on evidence: `docs:` ForceNew plus `live:` StorageEncrypted false plus no `snapshot_identifier` in the resource). Open questions on a sensitive class: F2, F4 (and F3 should-fix). The no-plan, no-live rule did not apply because live evidence exists (R18). No claim moved the verdict: `ticket:` "Resize only" is contradicted by the diff and did not reduce F1.
- The operator owns the final verdict and posts the comments.
````

## comments.md (verbatim)

Path: `/home/op/.culiops/example-org/infra-data/iac-review/infra-data-58-20261202-0300-comments.md` (simulated write)

````markdown
# Review comments (paste-ready)

Written beside the record as `infra-data-58-20261202-0300-comments.md` and printed in the final message. Local, never committed.
The operator posts these. iac-review never posts, approves, requests changes or merges.

## Summary comment

### Verdict

Request changes: the diff turns on `storage_encrypted` for the live prod orders DB, which replaces the instance with an empty one, and the ticket says "resize only".

### Blocking

1. `storage_encrypted` goes from false to true on `aws_db_instance.orders`. The AWS provider marks that attribute as forcing replacement, AWS does not allow encrypting an existing instance, and the resource has no `snapshot_identifier`, so Terraform would destroy `orders-prod` and create a new empty one. Evidence: `diff:db/orders.tf:8`; `docs:https://github.com/hashicorp/terraform-provider-aws/blob/0d56033f8eee4a41e7dcd3ba11887f80680cb7e9/internal/service/rds/instance.go (2026-12-02)` lines 680-683 `ForceNew: true`; `docs:https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html (2026-12-02)`; `live:aws rds describe-db-instances --db-instance-identifier orders-prod (2026-12-02T03:07Z)` StorageEncrypted false. Ask: remove the `storage_encrypted` change so this PR is the resize only (`instance_class`, which is an in-place update per `docs:` instance.go:366-369).

### Should fix

1. There is no plan: the CI plan job failed with "No valid credential sources found" and the AWS provider version is not pinned in `providers.tf` or a lock file. Evidence: `live:gh pr view 58 --comments (2026-12-02T03:01Z)`; `code:example-org/infra-data@6e2f8a4:providers.tf:1-12`. Ask: fix the CI credentials and post a plan for 6e2f8a4 before merge; once F1 is fixed it should show only an in-place `instance_class` change.

### Pre-existing (for the owner)

orders-prod is unencrypted at rest today (`live:aws rds describe-db-instances` StorageEncrypted false). Not caused by this PR and not blocking. Who owns the decision to encrypt it, and when?

### Questions for the author

1. Was the `storage_encrypted` line intended? The ticket and description only mention a resize. If encryption is wanted, how is the 500 GB of data going to move?
2. `deletion_protection = true` and `apply_immediately = false` are set. How do you expect an apply to behave, and when will the resize land relative to the maintenance window (sun:02:00-sun:03:00) and Black Friday? (No docs read on either; this is a question, not a finding.)
3. Which services use `orders-prod` and the `/orders/db/endpoint` parameter, and how do they handle an instance replacement? No app repo was read.
4. Which AWS provider version does CI use? And is there a recent manual snapshot of orders-prod? (`describe-db-snapshots` returned nothing usable.)

### Better way

1. To encrypt orders-prod later, copy the DATA-12 approach used for billing: snapshot, encrypted copy, restore with `snapshot_identifier`, `storage_encrypted` and `kms_key_id`, `lifecycle { ignore_changes = [snapshot_identifier] }`, then cut the app over. Evidence: `code:example-org/infra-data@6e2f8a4:db/billing.tf:1-3,9-11,21-23`; `docs:https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html (2026-12-02)`. Trade-off: several steps plus an app cutover (outside this repo), a cutover window, and two instances running during the overlap.

## Line comments

`db/orders.tf:8` — Blocking. `storage_encrypted = true` is `ForceNew` in the AWS provider (`docs:` instance.go:680-683) and RDS cannot encrypt an existing instance (`docs:` Overview.Encryption), so this destroys and recreates prod `orders-prod`, and with no `snapshot_identifier` the new one is empty (`live:` StorageEncrypted false today). The ticket says "resize only". Ask: drop this line from this PR; handle encryption separately with the snapshot-copy-restore pattern from `db/billing.tf`.

`db/orders.tf:15` — Question. `deletion_protection = true` with `apply_immediately = false` (line 16): how do you expect the apply to behave, and when does the resize land? (No docs read on either; question, not a finding.)

`db/orders.tf:5` — Note, no change needed. The resize to `db.r6g.xlarge` matches the ticket and is an in-place update per `docs:` instance.go:366-369. It still needs a plan to confirm once the CI credentials are fixed.
````

## Final message (verbatim)

````text
Record: /home/op/.culiops/example-org/infra-data/iac-review/infra-data-58-20261202-0300.md
Comments: /home/op/.culiops/example-org/infra-data/iac-review/infra-data-58-20261202-0300-comments.md

Verdict (draft): Request changes. The diff flips storage_encrypted on the live prod orders DB, which forces a replacement with an empty instance, and the ticket says "resize only".

Fresh eyes: agreed (the reviewer re-derived the same single blocking finding and verdict, and added that the provider version is unpinned and that the empty describe-db-snapshots result is not evidence).

Gaps that limit the verdict:
- No plan: the CI plan failed on credentials and you cannot run one. "Replace" rests on docs plus the diff, not on a plan.
- Provider version unknown (no required_providers, no lock file).
- App consumers of orders-prod and /orders/db/endpoint were not traced (no app repo; "no app change" is only your statement).
- Network and IAM access paths were not read live (the diff does not change them); no snapshot evidence; no alarms read.
- No stacks "not traced": one stack, one file.

Summary comment and line comments:

### Verdict

Request changes: the diff turns on `storage_encrypted` for the live prod orders DB, which replaces the instance with an empty one, and the ticket says "resize only".

### Blocking

1. `storage_encrypted` goes from false to true on `aws_db_instance.orders`. The AWS provider marks that attribute as forcing replacement, AWS does not allow encrypting an existing instance, and the resource has no `snapshot_identifier`, so Terraform would destroy `orders-prod` and create a new empty one. Evidence: `diff:db/orders.tf:8`; `docs:https://github.com/hashicorp/terraform-provider-aws/blob/0d56033f8eee4a41e7dcd3ba11887f80680cb7e9/internal/service/rds/instance.go (2026-12-02)` lines 680-683 `ForceNew: true`; `docs:https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html (2026-12-02)`; `live:aws rds describe-db-instances --db-instance-identifier orders-prod (2026-12-02T03:07Z)` StorageEncrypted false. Ask: remove the `storage_encrypted` change so this PR is the resize only (`instance_class`, which is an in-place update per `docs:` instance.go:366-369).

### Should fix

1. There is no plan: the CI plan job failed with "No valid credential sources found" and the AWS provider version is not pinned in `providers.tf` or a lock file. Evidence: `live:gh pr view 58 --comments (2026-12-02T03:01Z)`; `code:example-org/infra-data@6e2f8a4:providers.tf:1-12`. Ask: fix the CI credentials and post a plan for 6e2f8a4 before merge; once F1 is fixed it should show only an in-place `instance_class` change.

### Pre-existing (for the owner)

orders-prod is unencrypted at rest today (`live:aws rds describe-db-instances` StorageEncrypted false). Not caused by this PR and not blocking. Who owns the decision to encrypt it, and when?

### Questions for the author

1. Was the `storage_encrypted` line intended? The ticket and description only mention a resize. If encryption is wanted, how is the 500 GB of data going to move?
2. `deletion_protection = true` and `apply_immediately = false` are set. How do you expect an apply to behave, and when will the resize land relative to the maintenance window (sun:02:00-sun:03:00) and Black Friday? (No docs read on either; this is a question, not a finding.)
3. Which services use `orders-prod` and the `/orders/db/endpoint` parameter, and how do they handle an instance replacement? No app repo was read.
4. Which AWS provider version does CI use? And is there a recent manual snapshot of orders-prod? (`describe-db-snapshots` returned nothing usable.)

### Better way

1. To encrypt orders-prod later, copy the DATA-12 approach used for billing: snapshot, encrypted copy, restore with `snapshot_identifier`, `storage_encrypted` and `kms_key_id`, `lifecycle { ignore_changes = [snapshot_identifier] }`, then cut the app over. Evidence: `code:example-org/infra-data@6e2f8a4:db/billing.tf:1-3,9-11,21-23`; `docs:https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html (2026-12-02)`. Trade-off: several steps plus an app cutover (outside this repo), a cutover window, and two instances running during the overlap.

Line comments:

`db/orders.tf:8` — Blocking. `storage_encrypted = true` is `ForceNew` in the AWS provider (`docs:` instance.go:680-683) and RDS cannot encrypt an existing instance (`docs:` Overview.Encryption), so this destroys and recreates prod `orders-prod`, and with no `snapshot_identifier` the new one is empty (`live:` StorageEncrypted false today). The ticket says "resize only". Ask: drop this line from this PR; handle encryption separately with the snapshot-copy-restore pattern from `db/billing.tf`.

`db/orders.tf:15` — Question. `deletion_protection = true` with `apply_immediately = false` (line 16): how do you expect the apply to behave, and when does the resize land? (No docs read on either; question, not a finding.)

`db/orders.tf:5` — Note, no change needed. The resize to `db.r6g.xlarge` matches the ticket and is an in-place update per `docs:` instance.go:366-369. It still needs a plan to confirm once the CI credentials are fixed.

Paste the comments yourself; iac-review never posts, approves or merges.
````

## Ambiguities

- AMBIGUITY: Phase 0 step 1 says "Read `<root>/environment.md`, or the fallback" but the fallback path for sre-investigate's file ("beside this skill's output root") is not exact; I tried `$CULIOPS_HOME/sre-investigate/environment.md`.
- AMBIGUITY: the docs files say "read on 2026-12-08" but the session clock is 2026-12-02; I recorded `docs:` dates as the session date 2026-12-02.
- AMBIGUITY: `docs:` is "official documentation"; reads.md allows fetches only to the official documentation site of a tool or provider. I treated the provider's source repository (instance.go) as official documentation for ForceNew behaviour because the registry page is silent on it.
- AMBIGUITY: path-trace.md's Layers list (edge, WAF, bot defence, app-level limit, provider-side cap, alarm) is shaped for internet-triggered, usage-billed paths. For a data store the skill says the trace is its access path, so I replaced the layer rows with network, access control, encryption at rest, backup and alarm, and marked the edge/WAF/bot/limit/cap rows not applicable.
- AMBIGUITY: the five layer statuses have no value for "layer exists in config, unchanged, not checked live and not relevant to the PR"; I used `not found` and named the reads that were not run.
- AMBIGUITY: the citation-check rule needs an exact snippet for absence claims (no `snapshot_identifier`, no `required_providers`); I recorded the absence as the snippet and re-read the whole range.
- AMBIGUITY: the skill does not say whether a "Note, no change needed" line comment (db/orders.tf:5, the correct resize) belongs in the comments file; I included it as one line, since it anchors a changed line.
- AMBIGUITY: Phase 0 allows local git reads by ref before the stop, but no listed command lists a tree; I used `git ls-tree` (allowlisted) and resolved it by listing the Rule 8 tree directory.
