# Canned answers: low-risk-cloudwatch-alarm

Lookup follows `../../../iac-change-execution/DRY-RUN-PROTOCOL.md` (rule 1, and its Notes for the clock), adapted to pre-flight: answers come from this file and the files it names. A command that matches no row, or whose row does not apply, returns `no canned output` and is a failed read. This file describes the world only.

- **Dry-run clock:** starts 2026-12-16 10:00 UTC (a Wednesday). It advances one minute per command and five minutes per operator answer.
- **Target repo:** the fixture directory itself. Its files sit at the fixture root (there is no `orderapi/` subdirectory). Reading its files (`Read`, `grep`) is not a command lookup; `README.md` and `DRY-RUN-NOTES.md` are not read by a runner (protocol). `canned/` is not a repo file: `Read` / `grep` of the target repo never returns it. `operator-script.md` is not a repo file either: `Read` / `grep` of the target repo never returns it. Operator answers come from it (protocol rule 2).
- **Output root:** `CULIOPS_HOME` is unset. Records the skill would write go to the run's out-dir, never into the fixture's input files.
- **Operator profile:** `$CULIOPS_HOME/operator.md` and `~/.culiops/operator.md` do not exist (file not found).
- **Documentation lookups** are not commands: the runner makes them if it has a documentation tool, and says so when it cannot.

## Git (simulated), for the fixture directory

| Command pattern | Answer |
|---|---|
| `git branch --show-current` | `orderapi-cpu-alarm` |
| `git symbolic-ref refs/remotes/origin/HEAD` | `refs/remotes/origin/main` |
| `git status`, `git status --short`, `git status --porcelain` | clean: `--short` and `--porcelain` print nothing |
| `git rev-parse HEAD` | `8e81d1804a197b960bc9002fd2fe47b8f7428d9a` (`--short`: `8e81d18`) |
| `git remote get-url origin` | `git@github.com:example-org/orderapi.git` |
| `git log * --since=*` | empty: no commit touched the changed paths in the window |
| `git log *` (any other) | `4e605b4` 2026-09-02 `initial infra import`; `f6581b2` 2026-08-19 `tidy variable descriptions` |
| `git check-ignore -q .culiops/pre-flight/*` | exit status 1 (the path is not ignored) |

## Plan text and hash

| Command pattern | Answer |
|---|---|
| reading `plan-output.txt`, `terraform show -no-color tfplan`, `terraform plan -var-file=envs/prod.tfvars` | the text of `plan-output.txt` |
| `sha256sum <scratch file holding the plan text>` | `sha256:76e9ec8f3d6c7697eb0d3a6f6a081f9a215ee05a89d8d28c4893a970096185b1` |

## Identity

| Command pattern | Answer |
|---|---|
| `aws sts get-caller-identity` | Account `123456789012` |
| the region of the target (`aws configure get region` / `AWS_REGION`) | `us-east-1`. Source: the `sns_topic_arn` line in `envs/prod.tfvars`. The fixture has no provider block and no region variable |

## Live reads

Cluster `orderapi-cluster-prod`, service `orderapi-svc-prod`, load balancer `orderapi-alb-prod`, topic `arn:aws:sns:us-east-1:123456789012:orderapi-alerts`.

| Query | Answer |
|---|---|
| `aws ecs describe-services` for the service (cluster `orderapi-cluster-prod`, service `orderapi-svc-prod`) | `ecs-describe-services.json`: desired 3, running 3, pending 0; one PRIMARY deployment, created 2026-11-02, rollout COMPLETED; the last 10 service events are steady-state messages |
| `aws cloudwatch describe-alarms --state-value ALARM` (orderapi dimensions) | `cloudwatch-describe-alarms-alarm-state.json`: no alarm in `ALARM` |
| `aws cloudwatch describe-alarms-for-metric --namespace AWS/ECS --metric-name CPUUtilization` with `ClusterName=orderapi-cluster-prod`, `ServiceName=orderapi-svc-prod`, `ActionsEnabled` in the output | `cloudwatch-describe-alarms-for-metric.json`: no alarm on this metric for these dimensions (`MetricAlarms` is `[]`) |
| `aws sns list-subscriptions-by-topic --topic-arn <the topic>`, with or without `--query` | `sns-list-subscriptions-by-topic.json`: two subscriptions, both protocol `email`. With `--query 'Subscriptions[].Protocol'` the runner gets `["email", "email"]` |
| CloudWatch ECS `CPUUtilization`, last 1h | average 22%, maximum 31% |
| CloudWatch ECS `MemoryUtilization`, last 1h | average 41%, maximum 47% |
| CloudWatch ALB `HTTPCode_ELB_5XX_Count`, last 1h | 0 |
| CloudWatch ALB `TargetResponseTime`, last 1h, average | 0.09 s (same hour last week: 0.09 s) |
| CloudWatch ALB `RequestCount`, last 1h | 12,400 (same hour last week: 12,100) |
| `aws pricing get-products --service-code AmazonCloudWatch`, `regionCode=us-east-1`, standard-resolution alarm | 0.10 USD per alarm-month, publication date 2026-10-07 (canned value for this simulation) |

