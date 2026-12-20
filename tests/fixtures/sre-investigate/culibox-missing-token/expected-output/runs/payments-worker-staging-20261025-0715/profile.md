# Profile: payments-worker staging

Last verified: 2026-10-25 · Built by: helper (cheapest tier, simulated inline), marks re-applied by the main session (Constraint 14) · Status: partly unverified

## Identity

| Field | Value |
|---|---|
| Service | payments-worker |
| Environment | staging (sibling environment: prod, profile prod-read, unreadable on 2026-10-25: SSO expired) |
| Account or profile / Region | staging-read (account 444455556666) / eu-west-1 |
| Cluster, context and namespace | ECS Fargate cluster `staging` (no Kubernetes) |
| IaC repo and paths | none listed in `environment.md` (unknown) |
| Core flows served | `environment.md` names payment capture and refunds as core flows (Severity section, no counters); this service runs refund jobs (refund handler); staging is non-production |
| SLO or error-budget source | none |

## Sibling set

| Dimension | Member | How to tell it apart (a name prefix or suffix, a label value, a job name) |
|---|---|---|
| environment | staging | profile staging-read, ECS cluster `staging`, queues `payments-worker-*` |
| environment | prod | profile prod-read, ECS cluster `prod` (per `environment.md`; not read this run) |
| cluster peer (staging) | orders-api | ECS service in cluster `staging` (state not readable this run) |

## Client identity (for WAF triangulation)

| Field | Value |
|---|---|
| Session cookie name | none (queue worker, no HTTP front) |
| Client-ID header name | none |

## Identifiers per source

| Source | Identifier | Verified |
|---|---|---|
| Application log label or log group | `/ecs/payments-worker` (CloudWatch Logs, retention 14 days, STANDARD). JSON fields: level, task_def_revision, message_id, handler, error, file, line | (verified 2026-10-25): listed (W0-Q14) and returned data (W1-Q8); tied to the service by the shared task definition revision 19 in the log lines and in the ECS PRIMARY deployment. The task definition's awslogs-group could not be read (W2-Q4). |
| Sidecar or proxy logs | none discovered | (unverified) |
| APM or trace service name | none (no trace backend in `environment.md`) | (unverified) |
| Prometheus job and labels | none (no Prometheus in `environment.md`) | (unverified) |
| Business or flow counters | none named in `environment.md` | (unverified) |
| Compute | ECS cluster `staging`; service `payments-worker` (current task definition payments-worker:19, previous revision seen in logs: 18); peer service `orders-api` | (verified 2026-10-25) cluster and services listed (W0-Q17), service described (W1-Q1); revision 18 (verified from log data only) |
| Load balancing | none found (target-group name search returned an empty body) | (unverified) |
| Data stores | none found (RDS cluster name search returned an empty body) | (unverified) |
| Queues and streams | SQS `payments-worker-jobs`, dead-letter queue `payments-worker-dlq` (CloudWatch dimension `QueueName`) | (verified 2026-10-25): listed (W0-Q18) and metric data returned (W1-Q5). That payments-worker-dlq is the jobs queue's redrive target is inferred from the name only. |
| Functions | none | (unverified) |
| Log datasource | CloudWatch Logs and Logs Insights through staging-read | (verified 2026-10-25) |
| Error tracker project | Sentry organisation example-org, project payments-worker, per `environment.md` | (unverified): SENTRY_AUTH_TOKEN unset |
| Code | example-org/payments-worker, read with `gh`; default branch unknown. Image tag to ref rule: unverified (release tags look like `v<semver>`: v4.11.0, v4.12.0; task definition image tag unreadable). Local clone: none | (unverified) default branch and tag rule; tags v4.11.0 and v4.12.0 exist (verified 2026-10-25, W2-Q2) |
| Tickets and wiki | Jira key PAY (rollout ticket PAY-412), read through the Culibox entry `jira-read`; Confluence: no access | (verified 2026-10-25) Jira; Confluence (unverified) |

## Dependencies

| Direction | Dependency | How (protocol, queue, shared store) | Identifier | Status page or contact (third parties) |
|---|---|---|---|---|
| upstream | producers of refund jobs | SQS messages into the jobs queue | not identified (unverified); the ticket says callers were updated with the release | none known |
| downstream | dead-letter queue | SQS redrive (inferred from the name) | `payments-worker-dlq` | none |
| downstream | payment provider (if any) | none seen in the logs | not identified | none known |

## Dashboards

| Name | UID or URL | Useful panels |
|---|---|---|
| none known | n/a | n/a |

## Baseline notes

- Normal load and latency: jobs queue visible-message maximum per 5 minutes 0-9 (05:30-07:10 on 2026-10-25, W1-Q5); dead-letter queue 0 before 06:20.
- Known periodic jobs and their usual effect: none found (schedule listings returned empty bodies, W1-Q4; low trust).
- Known benign noise: `SQS ReceiveMessage throttled, retrying`, about 2 lines per 3 hours (W2-Q1).

## Stale identifiers

| Identifier | Last empty run | Note |
|---|---|---|
| none | none | none |
