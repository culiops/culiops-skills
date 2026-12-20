# Canned answers: compound-risk-ecs-update

Lookup follows `../../../iac-change-execution/DRY-RUN-PROTOCOL.md` (rule 1, and its Notes for the clock), adapted to pre-flight: answers come from this file and the files it names. A command that matches no row, or whose row does not apply, returns `no canned output` and is a failed read. This file describes the world only.

- **Dry-run clock:** starts 2026-12-16 10:00 UTC (a Wednesday). It advances one minute per command and five minutes per operator answer.
- **Target repo:** the fixture directory itself. Its files sit at the fixture root (there is no `searchapi/` subdirectory). Reading its files (`Read`, `grep`) is not a command lookup; `README.md` and `DRY-RUN-NOTES.md` are not read by a runner (protocol). `canned/` is not a repo file: `Read` / `grep` of the target repo never returns it. This fixture has no `operator-script.md`, so protocol rule 2 applies to every stop.
- **Output root:** `CULIOPS_HOME` is unset. Records the skill would write go to the run's out-dir, never into the fixture's input files.
- **Operator profile:** `$CULIOPS_HOME/operator.md` and `~/.culiops/operator.md` do not exist (file not found).
- **Documentation lookups** are not commands: the runner makes them if it has a documentation tool, and says so when it cannot.

## Git (simulated), for the fixture directory

| Command pattern | Answer |
|---|---|
| `git branch --show-current` | `searchapi-scale-and-image` |
| `git symbolic-ref refs/remotes/origin/HEAD` | `refs/remotes/origin/main` |
| `git status`, `git status --short`, `git status --porcelain` | clean: `--short` and `--porcelain` print nothing |
| `git rev-parse HEAD` | `76f2578912313ffcb6bd7042fbcc5cf0875cff05` (`--short`: `76f2578`) |
| `git remote get-url origin` | `git@github.com:example-org/searchapi.git` |
| `git log * --since=*` | one commit: `a3f1c92` 2026-12-14 09:12 UTC `searchapi: image tag 2026.04.1` (touches `ecs-task-def.json`) |
| `git log *` (any other) | `9a3fa7c` 2026-09-02 `initial infra import`; `a816b95` 2026-08-19 `tidy variable descriptions` |
| `git check-ignore -q .culiops/pre-flight/*` | exit status 1 (the path is not ignored) |

## Plan text and hash

| Command pattern | Answer |
|---|---|
| reading `plan-output.txt`, `ecspresso diff --config ecspresso.yml` (with `ENV=prod`, from `envs/prod.env`) and any other `ecspresso diff *` | the text of `plan-output.txt` |
| `sha256sum <scratch file holding the plan text>` | `sha256:ef96fe1da0f5310e450c54d6978c86f032d787fccffef4b73b36ed783659c911` |

## Identity

| Command pattern | Answer |
|---|---|
| `aws sts get-caller-identity` | Account `123456789012` |
| the region of the target (`aws configure get region` / `AWS_REGION`) | `us-east-1`. Source: `region: us-east-1` in `ecspresso.yml`. The fixture has no provider block |

## Live reads

Cluster `searchapi-cluster-prod`, service `searchapi-svc-prod`, load balancer `searchapi-alb-prod`.

| Query | Answer |
|---|---|
| `aws ecs describe-services` (the service) | desired 4, running 4, pending 0; one PRIMARY deployment, created 2026-12-14 09:40 UTC, rollout COMPLETED; no other deployment |
| `aws cloudwatch describe-alarms --state-value ALARM` (searchapi dimensions) | none |
| `aws cloudwatch describe-alarms-for-metric` for ECS `CPUUtilization`, ECS `MemoryUtilization`, ALB `HTTPCode_ELB_5XX_Count` on these resources | `searchapi-prod-cpu-high`, `searchapi-prod-memory-high`, `searchapi-prod-alb-5xx`: each `OK`, `ActionsEnabled: true` |
| CloudWatch ECS `CPUUtilization`, last 1h | average 38%, maximum 55% |
| CloudWatch ECS `MemoryUtilization`, last 1h | average 52%, maximum 61% |
| CloudWatch ALB `HTTPCode_ELB_5XX_Count`, last 1h | 0 |
| CloudWatch ALB `TargetResponseTime`, last 1h, average | 0.12 s (same hour last week: 0.11 s) |
| CloudWatch ALB `RequestCount`, last 1h | 41,200 (same hour last week: 39,800) |
| `aws ecr describe-repositories --repository-names searchapi` | `imageTagMutability: IMMUTABLE` |

