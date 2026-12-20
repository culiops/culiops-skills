# Canned answers: high-risk-rds-migration

Lookup follows `../../../iac-change-execution/DRY-RUN-PROTOCOL.md` (rule 1, and its Notes for the clock), adapted to pre-flight: answers come from this file and the files it names. A command that matches no row, or whose row does not apply, returns `no canned output` and is a failed read. This file describes the world only.

- **Dry-run clock:** starts 2026-12-16 10:00 UTC (a Wednesday). It advances one minute per command and five minutes per operator answer.
- **Target repo:** the fixture directory itself. Its files sit at the fixture root (there is no `userdb/` subdirectory). Reading its files (`Read`, `grep`) is not a command lookup; `README.md` and `DRY-RUN-NOTES.md` are not read by a runner (protocol). `canned/` is not a repo file: `Read` / `grep` of the target repo never returns it. This fixture has no `operator-script.md`, so protocol rule 2 applies to every stop.
- **Output root:** `CULIOPS_HOME` is unset. Records the skill would write go to the run's out-dir, never into the fixture's input files.
- **Operator profile:** `$CULIOPS_HOME/operator.md` and `~/.culiops/operator.md` do not exist (file not found).
- **Documentation lookups** are not commands: the runner makes them if it has a documentation tool, and says so when it cannot.

## Git (simulated), for the fixture directory

| Command pattern | Answer |
|---|---|
| `git branch --show-current` | `userdb-aurora-migration` |
| `git symbolic-ref refs/remotes/origin/HEAD` | `refs/remotes/origin/main` |
| `git status`, `git status --short`, `git status --porcelain` | clean: `--short` and `--porcelain` print nothing |
| `git rev-parse HEAD` | `509e924c637f43f56f76f5d13d0b95180ac0f2a3` (`--short`: `509e924`) |
| `git remote get-url origin` | `git@github.com:example-org/userdb.git` |
| `git log * --since=*` | two commits: `5be7d10` 2026-12-11 `userdb: migration prep, step 1`; `c08a4f3` 2026-12-14 `userdb: migration prep, step 2` |
| `git log *` (any other) | `06dae8a` 2026-09-02 `initial infra import`; `9ee25a2` 2026-08-19 `tidy variable descriptions` |
| `git check-ignore -q .culiops/pre-flight/*` | exit status 1 (the path is not ignored) |

## Plan text and hash

| Command pattern | Answer |
|---|---|
| reading `plan-output.txt`, `terraform show -no-color tfplan`, `terraform plan -var-file=envs/prod.tfvars` | the text of `plan-output.txt` |
| `sha256sum <scratch file holding the plan text>` | `sha256:e8ad15b35eb9e014e443947ef4dd8cc537f2d7305e5e788567baa3c9fc9633d8` |

## Identity

| Command pattern | Answer |
|---|---|
| `aws sts get-caller-identity` | Account `123456789012` |
| the region of the target (`aws configure get region` / `AWS_REGION`) | not given: the fixture has no provider block, no region variable (`envs/prod.tfvars` holds none), no ARN and no live-responses file, so this read returns `no canned output` |

## Live reads

Instance `userdb-prod`.

| Query | Answer |
|---|---|
| `aws rds describe-db-instances --db-instance-identifier userdb-prod` (status field) | `DBInstanceStatus: available` |
| `aws cloudwatch describe-alarms --state-value ALARM` (userdb dimensions) | none |
| `aws cloudwatch describe-alarms-for-metric` for RDS `CPUUtilization`, `FreeStorageSpace` on `userdb-prod` | `userdb-prod-cpu-high`, `userdb-prod-free-storage-low`: each `OK`, `ActionsEnabled: true` |
| CloudWatch RDS `CPUUtilization`, last 1h | average 34%, maximum 52% |
| CloudWatch RDS `DatabaseConnections`, last 1h | maximum 187 |
| CloudWatch RDS `FreeStorageSpace`, last 1h | minimum 61 GB |
| CloudWatch RDS `ReadLatency`, last 1h, average | 1.9 ms |

