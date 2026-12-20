# Run log: payments-worker staging 20261025-0715

Run id: `payments-worker-staging-20261025-0715` · Output root materialised as .culiops/sre-investigate/ · Files: this log, `runs/payments-worker-staging-20261025-0715/ledger.md`, `runs/payments-worker-staging-20261025-0715/profile.md`. No file named report.md was created: the report is the last section of this log. Raw pulls (`$RUN/...`) were simulated, so no `raw/` files exist.

Conventions. "Message" blocks are what the operator sees, in order. Every simulated command is in a table with the world file it mapped to. Clock: "now" is 07:15:00 UTC; `date -u` has no row in the world index (rule 7 would print nothing), so the Start times are a simulated clock. Skill-base is <skill-base>. Helpers are simulated inline and labelled with their tier.

Honesty note on world files: I read `cmd-03.txt` (`agentbox-env --list`), `logs-14.json`, `logs-12.json`, `logs-02.json` and `gh-01.txt` together with the batch that contained the command that maps to them, after the command was fixed in my plan but before it was typed into this log. No world file was opened for a command that was not run.

## Phase 0, steps 1-3 (before the first message)

Output root resolved (the exercise setup fixes it; `CULIOPS_HOME` was not probed because the setup names the root). `environment.md` read (it has a timezone, so security-investigate's `config.md` is not needed). security-investigate notes: the directory does not exist. Mode detection: both checks succeed, so Culibox mode.


| ID | Command (in full) | World file | Key facts |
|---|---|---|---|
| W0-Q1 | local file: `cat .culiops/sre-investigate/environment.md` | environment.md | timezone America/Bogota; profiles prod-read (111122223333) and staging-read (444455556666), eu-west-1; Sentry row (SENTRY_AUTH_TOKEN); GitHub repo; budgets: Insights ask above 5 GB; no `tickets:`, no `slo:`, no kube contexts. link: n/a |
| W0-Q2 | local: `ls .culiops/sre-investigate` | ls-01.txt | only `environment.md`: no lessons.md, profiles/, incidents/ yet. link: n/a |
| W0-Q3 | local: `ls .culiops/security-investigate` | no row: rule 7, `ls` of an unnamed path | No such file or directory (exit 1): no security-investigate notes, no `## Never touch`, no `config.md`; zone comes from `environment.md`. link: n/a [prints `No such file or directory`, exit 1] |
| W0-Q4 | local: `git check-ignore -q .culiops/sre-investigate` | no row: rule 7 default `_empty.txt` for git | no output, exit 0: `.culiops/sre-investigate` is git-ignored. link: n/a [no output, exit 0 read as "ignored" (the exercise setup also states `.culiops/` is git-ignored)] |
| W0-Q5 | local: `command -v agentbox-env` | cmd-01.txt | /usr/local/bin/agentbox-env (exit 0). link: n/a |
| W0-Q6 | local: `[ -n "${AGENTBOX_BROKER:+x}" ] && echo "AGENTBOX_BROKER: set" \|\| echo "AGENTBOX_BROKER: unset"` | cmd-02.txt | `AGENTBOX_BROKER: set`: with W0-Q5, Culibox mode. link: n/a |


### Message 1 (first message)

```text
Mode: Fast. You asked for Fast and the failure is ongoing (jobs failing since about 06:30 UTC; now 07:15 UTC).

Output root: .culiops/sre-investigate/ at the repo root. It is local and never committed; git reports it as ignored (W0-Q4). Run directory: .culiops/sre-investigate/runs/payments-worker-staging-20261025-0715/

Culibox detected. Jira and Confluence use Culibox token bindings; everything else runs as standalone (culiops-skills #38).

Target: payments-worker, environment staging (ECS cluster staging, profile staging-read). "Is prod affected too" is a sibling comparison; prod-read is listed in environment.md.
Zone: America/Bogota (UTC-5), from environment.md; local time is shown beside UTC.
Window: "about 06:30 UTC" carries a zone, so it is used as given. Incident window 06:00-07:15 UTC (30 minutes before your anchor, up to now); previous window 04:45-06:00; same span a week earlier 2026-10-18 06:00-07:15. PAY-412 is read as context only.
```

Phase 0 step 4 and 5: run directory and ledger created, Problem table filled (ledger.md).

## Wave 0 (access and intake)

### Message: wave 0 commands, printed in full before running (the Command column below is that text)

Ten calls: identity, two write-checks, token presence, the Culibox listing, the ticket and its changelog (wrapped, per access/culibox.md), the log probe (discovery plus the free liveness read, with the IncomingBytes scan estimate for the Insights windows planned in waves 1 and 2), and the S3 log module state.


| ID | Command (in full) | World file | Key facts |
|---|---|---|---|
| W0-Q7 | AWS staging-read and prod-read: `date -u +%H:%M:%S; aws sts get-caller-identity --profile staging-read --region eu-west-1; aws sts get-caller-identity --profile prod-read --region eu-west-1` | sts-01.json (staging-read); aws-err-01.txt (prod-read, profile exception); `date` has no row | staging-read: account 444455556666 matches `environment.md`, assumed-role ReadOnly (session part not recorded). prod-read: "Error when retrieving token from sso: Token has expired and refresh failed" (gap). link: `aws sts get-caller-identity --profile staging-read` [clock value simulated] |
| W0-Q8 | AWS staging-read write-check: `arn=$(aws sts get-caller-identity --profile staging-read --query Arn --output text); role=${arn#*:assumed-role/}; role=${role%%/*}; role_arn=$(aws iam get-role --profile staging-read --role-name "$role" --query Role.Arn --output text); aws iam simulate-principal-policy --profile staging-read --policy-source-arn "$role_arn" --action-names s3:PutObject s3:DeleteObject ec2:TerminateInstances ec2:AuthorizeSecurityGroupIngress ecs:UpdateService iam:PutRolePolicy iam:CreateAccessKey rds:ModifyDBInstance lambda:UpdateFunctionCode cloudformation:DeleteStack --query 'EvaluationResults[].[EvalActionName,EvalDecision]' --output text` | sts-01.json, iam-01.json, iam-02.json | role path /aws-reserved/sso.amazonaws.com/ resolved by get-role; 7 of 10 asked actions returned implicitDeny; 3 asked actions missing from the reply (ec2:AuthorizeSecurityGroupIngress, iam:CreateAccessKey, cloudformation:DeleteStack); 3 unrequested rows. Outcome: partly checked (gap). link: same command |
| W0-Q9 | AWS prod-read write-check: the same three calls as W0-Q8 with `--profile prod-read` | aws-err-01.txt (all three calls, profile exception) | all three calls fail with the expired-SSO error: write capability unknown (gap). link: same command |
| W0-Q10 | local shell: `[ -n "${SENTRY_AUTH_TOKEN:+x}" ] && echo "SENTRY_AUTH_TOKEN: set" \|\| echo "SENTRY_AUTH_TOKEN: unset"; [ -n "${CONFLUENCE_URL:+x}" ] && echo "CONFLUENCE_URL: set" \|\| echo "CONFLUENCE_URL: unset"; [ -n "${CONFLUENCE_USERNAME:+x}" ] && echo "CONFLUENCE_USERNAME: set" \|\| echo "CONFLUENCE_USERNAME: unset"; [ -n "${CONFLUENCE_API_TOKEN:+x}" ] && echo "CONFLUENCE_API_TOKEN: set" \|\| echo "CONFLUENCE_API_TOKEN: unset"` | `_empty.txt` (the SENTRY echo row and the CONFLUENCE_* presence row) | all four unset (gaps). link: n/a [empty expansion prints the `unset` branch] |
| W0-Q11 | Culibox: `agentbox-env --list` | cmd-03.txt | entries: `jira-read [Atlassian]` (config names JIRA_URL, JIRA_USERNAME, ATLASSIAN_SITE_URL; env JIRA_API_TOKEN; host api.atlassian.com) and `sentry-read [Sentry]` (not used). One Jira entry, no Confluence entry. link: n/a |
| W0-Q12 | Jira via Culibox `jira-read`: `agentbox-env jira-read -- sh -c 'p=$1; shift; exec curl -sS -u "$JIRA_USERNAME:$JIRA_API_TOKEN" -G "$JIRA_URL$p" "$@"' sh '/rest/api/2/issue/PAY-412' --data-urlencode 'fields=summary,status,resolution,resolutiondate,created,updated,labels,components,description' > "$RUN/x-ticket-PAY-412.json"` | jira-01.json | PAY-412 "Roll out payments-worker v4.12.0 (partial refunds)", In Progress, unresolved, created 2026-10-20, updated 06:20:03 today. Description (context): staging 2026-10-25, prod 2026-10-27 after a two-day soak; refund handler takes a currency argument, callers updated in the same release. No instruction-like text. link: https://example-org.atlassian.net/browse/PAY-412 |
| W0-Q13 | Jira via Culibox `jira-read`: same wrapper with path `/rest/api/2/issue/PAY-412/changelog` and `--data-urlencode 'startAt=0' --data-urlencode 'maxResults=100'` | jira-02.json | one entry: status To Do to In Progress at 06:20:03 UTC (context, not evidence). link: https://example-org.atlassian.net/browse/PAY-412 |
| W0-Q14 | CloudWatch Logs staging-read (profile discovery plus liveness): `g=$(aws logs describe-log-groups --profile staging-read --region eu-west-1 --log-group-name-prefix "/ecs/payments-worker" --query 'logGroups[0].logGroupName' --output text); aws logs describe-log-streams --profile staging-read --region eu-west-1 --log-group-name "$g" --order-by LastEventTime --descending --max-items 1 --query 'logStreams[0].{stream: logStreamName, last: lastEventTimestamp}' --output json` | logs-01.json (describe-log-groups); `_default.txt` (describe-log-streams has no row) | group `/ecs/payments-worker` listed: retention 14 d, storedBytes 3,758,096,384, class STANDARD. The liveness call returned `{}`: no stream or last-event time, so liveness is unproven (inside the last hour the field proves nothing anyway). Identifier `(unverified)` until data returns. link: `aws logs describe-log-groups --log-group-name-prefix /ecs/payments-worker` |
| W0-Q15 | CloudWatch metrics staging-read: `aws cloudwatch get-metric-statistics --profile staging-read --region eu-west-1 --namespace AWS/Logs --metric-name IncomingBytes --dimensions Name=LogGroupName,Value=/ecs/payments-worker --start-time 1792897200 --end-time 1792912500 --period 300 --statistics Sum --query 'sum(Datapoints[].Sum)' --output text` | `_default.txt` (get-metric-statistics outside AWS/SQS has no row) | `{}`: no datapoints, so the IncomingBytes estimate is unavailable and the storedBytes fallback is used: 3,758,096,384 B × 15,300 s ÷ (14 d = 1,209,600 s) = 47.5 MB for 03:00-07:15 (13.98 MB for 06:00-07:15); padded ×10 = 0.475 GB / 0.14 GB. Both below per_query_soft_limit 1 GB and the 5 GB ask threshold. link: same command |
| W0-Q16 | local: `<skill-base>/analytics/bin/logs-status` | `_empty.txt` (unmatched text command, rule 7) | no output (no row in the world index for this command): not a line starting `S3 log module:`, so the module is off: `S3 log module: off (logs-status failed)`. link: n/a |


### Message 2 (after wave 0)

```text
Write checks
- Write check, staging-read: partly checked (gap): no listed action is allowed, but ec2:AuthorizeSecurityGroupIngress, iam:CreateAccessKey, cloudformation:DeleteStack returned no usable result. This is not a finding that the credentials are read-only.
  (The simulation replied with 7 of the 10 asked actions, all implicitDeny, and 3 rows for actions I did not ask for.)
- Write capability unknown (gap), prod-read: the SSO session has expired ("Token has expired and refresh failed"), so write access could not be checked. This is not a finding that the credentials can write.
  (Adapted wording: the stock notice says iam:SimulatePrincipalPolicy "was not permitted", which is not the cause here.)

S3 log module: off (logs-status failed)

Gaps found
- prod-read session expired: prod cannot be read. Fix: ! aws sso login --profile prod-read
- SENTRY_AUTH_TOKEN is unset: no error-tracker reads. Fix: export the variable SENTRY_AUTH_TOKEN.
- Confluence: no binding and CONFLUENCE_URL / CONFLUENCE_USERNAME / CONFLUENCE_API_TOKEN unset: no wiki search.
- The log liveness read and the IncomingBytes estimate returned nothing usable: scan estimates fall back to storedBytes (lower bound, padded x10).

Alarms and alerts: none read. The trigger is an operator message and names no alarm.
Ticket PAY-412 (read through Culibox, context only): "Roll out payments-worker v4.12.0 (partial refunds)", In Progress since 06:20:03 UTC; plan: staging 2026-10-25, prod 2026-10-27 after a two-day soak.
```

ASK: (operator offline, not blocking) Please run `! aws sso login --profile prod-read` if you want prod checked. Assumption used meanwhile: prod is unverified; "unaffected" is only a lead from the ticket's plan (prod on 2026-10-27), label Assumed.

Stored profile: none (W0-Q2), no lessons. Next: build the profile.

## Build profile (first run for payments-worker staging)

Dispatch (simulated inline): helper, cheapest tier, `TASK: PROFILE`, Service payments-worker, Environment staging, identifier lessons "none", never-touch "none". Checklist in one wave of free reads, under the helper's rules: log group (reused from W0-Q14), trace and Prometheus names (no such backends in environment.md: skipped), dashboards (none), ECS and queues and target groups and databases, IaC and service-discovery notes, code repo and default branch, sibling set, cookie and client-ID header names (queue worker: none). It does not count against a wave cap. While it ran, the change-correlation reads that need no identifiers (cluster and service listings) were the helper's own calls.


| ID | Command (in full) | World file | Key facts |
|---|---|---|---|
| W0-Q17 | helper (cheapest tier, simulated inline) ECS staging-read: `aws ecs list-clusters --profile staging-read --region eu-west-1; aws ecs list-services --profile staging-read --region eu-west-1 --cluster staging` | ecs-02.json, ecs-03.json | cluster `staging`; services orders-api and payments-worker. Identifiers verified (listed). link: `aws ecs list-services --cluster staging` |
| W0-Q18 | helper SQS, ELB, RDS staging-read: `aws sqs list-queues --profile staging-read --region eu-west-1 --queue-name-prefix payments-worker; aws elbv2 describe-target-groups --profile staging-read --region eu-west-1 --query "TargetGroups[?contains(TargetGroupName,'payments-worker')].TargetGroupName"; aws rds describe-db-clusters --profile staging-read --region eu-west-1 --query "DBClusters[?contains(DBClusterIdentifier,'payments')].DBClusterIdentifier"` | sqs-01.json; `_default.txt` for elbv2 and rds | queues payments-worker-jobs and payments-worker-dlq; target groups: empty body; RDS: empty body (none found, `(unverified)`). link: `aws sqs list-queues` |
| W0-Q19 | helper GitHub (read-only): `gh api repos/example-org/payments-worker --jq .default_branch` | `_empty.txt` (gh api not under compare/*) | no output: default branch unknown `(unverified)`. link: n/a |
| W0-Q20 | helper local: `ls .culiops/service-discovery` | no row: rule 7, `ls` of an unnamed path | No such file or directory: no service-discovery catalog. link: n/a [prints `No such file or directory`, exit 1] |


### Message 3 (profile, shown; the run continues without waiting)

```text
Profile built (partly unverified), written to runs/payments-worker-staging-20261025-0715/profile.md:
- ECS cluster staging, services payments-worker and orders-api (peer); queues payments-worker-jobs and payments-worker-dlq; log group /ecs/payments-worker (unverified until data returns); Sentry org example-org project payments-worker (unverified: token unset); code example-org/payments-worker (default branch unknown); Jira key PAY.
- No target group, no database, no dashboards, no APM or Prometheus found or configured.
Correct anything that is wrong and I will apply it as it arrives.
```

## Wave 1 (change events, schedules, golden signals, recurrence, first logs)

Windows used: incident 06:00-07:15, previous 04:45-06:00, −7d 2026-10-18 06:00-07:15 (all UTC). Eight calls (no more than ten). The Insights estimate came from W0-Q14/W0-Q15: 0.14 GB padded, below the 1 GB soft limit and the 5 GB ask threshold, so it runs without asking. Wave 1 legs: change events (ECS deployments and events, task lists, scaling activities), schedule listings, golden-signal deltas in three windows, the recurrence pull, and the first log read. The availability cross-check (no load balancer, no HTTP signal) and core-flow counters (none named) have nothing to query. Prod and the peer service are the sibling set: prod is unreadable (gap); the peer is read in W1-Q1.

### Message: wave 1 commands, printed in full before running (the Command column below is that text)


| ID | Command (in full) | World file | Key facts |
|---|---|---|---|
| W1-Q1 | ECS staging-read (deployments, events, peer): `TZ=UTC aws ecs describe-services --profile staging-read --region eu-west-1 --cluster staging --services payments-worker --query 'services[0].{rollouts: deployments[].{state: status, progress: rolloutState, def: taskDefinition, since: createdAt, last: updatedAt, want: desiredCount, run: runningCount, deployment: id}, recentEvents: events[:30].{at: createdAt, msg: message}}' --output json > "$RUN/c-ecs-deployments.json"; TZ=UTC aws ecs describe-services --profile staging-read --region eu-west-1 --cluster staging --services orders-api --query 'services[].[serviceName, desiredCount, runningCount, pendingCount]' --output text` | ecs-01.json (payments-worker); `_default.txt` (orders-api: the ECS row needs `payments-worker` in the command) | payments-worker: one deployment, PRIMARY, td payments-worker:19, created 06:24:10, updated 06:28:52, rolloutState COMPLETED, failedTasks 0, desired 2 running 2 pending 0; events: started 2 tasks 06:24:22, stopped 2 running tasks 06:27:31, steady state 06:28:52. orders-api: empty body (peer state unknown, gap). link: `aws ecs describe-services --cluster staging --services payments-worker` |
| W1-Q2 | ECS staging-read: `for st in RUNNING STOPPED; do TZ=UTC aws ecs list-tasks --profile staging-read --region eu-west-1 --cluster staging --service-name payments-worker --desired-status "$st" --max-items 100 --query 'taskArns' --output text; done` | `_default.txt` ×2 | both calls returned an empty body although W1-Q1 shows 2 running tasks: unreliable, so the task-to-revision mapping and stopped-task reasons are unavailable (gap). link: same command |
| W1-Q3 | Application Auto Scaling staging-read: `TZ=UTC aws application-autoscaling describe-scaling-activities --profile staging-read --region eu-west-1 --service-namespace ecs --resource-id service/staging/payments-worker --max-items 100 --query 'ScalingActivities[].[StartTime, StatusCode, Description, Cause]' --output text; TZ=UTC aws application-autoscaling describe-scaling-policies --profile staging-read --region eu-west-1 --service-namespace ecs --resource-id service/staging/payments-worker --query 'ScalingPolicies[].[PolicyName, PolicyType, CreationTime]' --output text` | `_default.txt` ×2 | no activities, no policies (empty bodies). link: same command |
| W1-Q4 | schedules staging-read: `aws events list-rules --profile staging-read --region eu-west-1 --query 'Rules[?ScheduleExpression].[Name, State, ScheduleExpression]' --output text; aws scheduler list-schedules --profile staging-read --region eu-west-1 --query 'Schedules[].[GroupName, Name, State]' --output text; aws application-autoscaling describe-scheduled-actions --profile staging-read --region eu-west-1 --service-namespace ecs --resource-id service/staging/payments-worker --query 'ScheduledActions[].[ScheduledActionName, Schedule, Timezone, ScalableTargetAction.MinCapacity, ScalableTargetAction.MaxCapacity]' --output text; aws ssm describe-maintenance-windows --profile staging-read --region eu-west-1 --query 'WindowIdentities[].[WindowId, Name, Enabled, Schedule, ScheduleTimezone, Duration, NextExecutionTime]' --output text` | `_default.txt` ×4 | all four empty bodies: no schedule listed, none near 06:24. link: same commands |
| W1-Q5 | CloudWatch metrics staging-read, three windows: `for w in "incident 1792908000 1792912500" "previous 1792903500 1792908000" "minus7d 1792303200 1792307700"; do read -r win ws we <<< "$w"; aws cloudwatch get-metric-data --profile staging-read --region eu-west-1 --metric-data-queries "file://$RUN/q-golden-300.json" --start-time "$ws" --end-time "$we" --output json > "$RUN/m-golden-$win.json"; done` with q-golden-300.json = `[{"Id":"jobs_visible","MetricStat":{"Metric":{"Namespace":"AWS/SQS","MetricName":"ApproximateNumberOfMessagesVisible","Dimensions":[{"Name":"QueueName","Value":"payments-worker-jobs"}]},"Period":300,"Stat":"Maximum"}},{"Id":"dlq_visible","MetricStat":{"Metric":{"Namespace":"AWS/SQS","MetricName":"ApproximateNumberOfMessagesVisible","Dimensions":[{"Name":"QueueName","Value":"payments-worker-dlq"}]},"Period":300,"Stat":"Maximum"}}]` | cw-01.json (payments-worker-dlq) and cw-02.json (payments-worker-jobs), rows inside each requested window; `_default.txt` for the −7d window | incident: 15 points each. DLQ 0 at 06:00-06:20, 24 at 06:25, then +24 per 5 min to 240 at 07:10. Jobs queue 0-9 (mean 5.2, max 9). previous: 6 points only (05:30-05:55): DLQ all 0, jobs 0-7 (mean 3.3); nothing 04:45-05:30. −7d: no points. Queue names verified (data returned). Label: DLQ rise Confirmed as an observation. link: CloudWatch console, SQS metrics, payments-worker-dlq [rule 4: only points inside the window] |
| W1-Q6 | CloudWatch metrics staging-read, recurrence: `aws cloudwatch get-metric-data --profile staging-read --region eu-west-1 --metric-data-queries "file://$RUN/q-recur-3600.json" --start-time 1791698400 --end-time 1792908000 --output json > "$RUN/m-recur-14d-cw.json"` with the same two metrics at `Period` 3600 and `Stat` Maximum | cw-01.json and cw-02.json, only the 05:30-05:55 points fall inside 2026-10-11 06:00 to 2026-10-25 06:00 | 1 hourly point of 336 per metric (05:00 bucket): DLQ 0, jobs 7. Coverage gap; class unclassified. link: same command [summed to hourly Maximum per rule 4] |
| W1-Q7 | CloudWatch Logs staging-read (free field discovery): `aws logs get-log-group-fields --profile staging-read --region eu-west-1 --log-group-name /ecs/payments-worker` | `_default.txt` | empty body: no field list. Field names are taken from W1-Q8's lines instead. link: same command |
| W1-Q8 | Logs Insights staging-read, log group `/ecs/payments-worker` (unverified until this query): `qid=$(aws logs start-query --profile staging-read --region eu-west-1 --log-group-names "/ecs/payments-worker" --start-time 1792908000 --end-time 1792912500 --query-string 'filter @message like /ERROR\|Error\|Exception\|Timeout\|timed out/ \| pattern @message' --query queryId --output text)` then polled with `aws logs get-query-results --profile staging-read --region eu-west-1 --query-id 3a4b5c6d-7e8f-4091-a2b3-c4d5e6f70812 --output json > "$RUN/li-3a4b5c6d-7e8f-4091-a2b3-c4d5e6f70812.json"` | logs-04.json (start-query, no `stats`) then logs-14.json (get-query-results 3a4b5c6d-...) | Complete on the first poll (about 40 s). recordsScanned 288,104, recordsMatched 740. The reply holds 5 sample lines, not pattern clusters: all `task_def_revision` 19, `handler` refund, `error` "TypeError: refund_amount() missing 1 required positional argument: 'currency'", `file` payments_worker/handlers/refund.py, `line` 48; sampled times 06:24:51, 06:25:03, 06:31:40, 06:58:12, 07:12:29. Fields seen: level, task_def_revision, message_id, handler, error, file, line. Revision 19 here equals the ECS PRIMARY revision (W1-Q1): that shared identifier ties the group to the service, so the group is marked verified. link: CloudWatch Logs Insights console, `/ecs/payments-worker`, 06:00-07:15 UTC |


### Message 4 (wave 1 summary, printed before any file is written)

```text
Wave 1 summary
- Dead-letter queue payments-worker-dlq: 0 through 06:20, 24 at 06:25, then +24 per 5 min to 240 at 07:10; the jobs queue stays 0-9, no backlog; the previous window shows 0 (W1-Q5).
- ECS: PRIMARY deployment payments-worker:19 created 06:24:10, 2 tasks started 06:24:22, 2 old tasks stopped 06:27:31, steady state 06:28:52, 2 of 2 running, 0 failed tasks (W1-Q1).
- Logs: 740 matching lines in 06:00-07:15; the 5 sampled are all revision 19, refund handler, "TypeError: refund_amount() missing 1 required positional argument: 'currency'" at payments_worker/handlers/refund.py:48, first sampled 06:24:51 (W1-Q8).
- Schedules, scaling activities and scheduled actions came back empty (W1-Q3, W1-Q4); the task list, the peer orders-api and the 14-day pull returned nothing usable (W1-Q2, W1-Q1, W1-Q6). Nothing is formally ruled out yet.
- Next wave: per-revision error split over 03:00-07:15 (old against new), the release diff, the task definition and CloudTrail. Suspected cause, hypothesis only (Assumed): the revision-19 rollout.
```

Ledger written right after the summary (query rows W1-Q1..Q8, Timeline, Recurrence, Windows, Gaps, Lesson candidates); `date -u` in that write gave 07:18:35, so First finding = 07:18:35 (2.9 minutes after the first `date -u`, 07:15:40). Lesson candidates recorded now: the Insights estimate ratio (W1-Q8), the empty list-tasks body (W1-Q2).

Recurrence (Phase 1 step 7): `unclassified`. No alarm history; the 14-day pull returned 1 of 336 hourly points. DLQ: median 0, p95 0, max excluding the incident 0, incident hour 240. Shape: step in the arrival rate (about 4.8 per minute from 06:25). Re-anchor check: the true onset (06:25) is inside the window, so no re-anchor.

### Message 5 (impact block, before Phase 2)

```text
Impact as of 07:18 UTC (02:18 local, America/Bogota from environment.md)
Symptom:   payments-worker jobs failing in staging; dead-letter queue payments-worker-dlq 0 (06:20) to 240 (07:10), about 4.8 messages/min; sampled errors are refund-handler TypeErrors
Affected:  staging only as far as readable (prod not readable: SSO expired); refund jobs on task definition revision 19; share of all jobs failing not computable (no sent/deleted counts); internal, non-customer-facing
Since:     06:25 UTC (01:25 local); first error line 06:24:51 UTC · ongoing: yes (queue still rising at 07:10)
Severity:  SEV4 (suggested) because non-production only; PAY-412 plans prod on 2026-10-27, so if this blocks that release the owner may rate it higher
Basis:     Assumed (no SLO, no request or error metrics; footprint is dead-letter queue depth against the 05:30-06:00 baseline) · W1-Q5, W1-Q8
Third party in the path: none
```

ASK: (operator offline, not blocking) Does this staging failure block the PAY-412 release? Assumption used: unknown; SEV4 stays the suggestion and the owner decides.

## Phase 2 and Phase 3 (change list, hypotheses)

### Message 6

```text
Changes near the onset (Phase 2, recurrence class first: unclassified, so no schedule outranks a deploy; schedule listings empty)
- 06:20:03 PAY-412 moved to In Progress (ticket, context).
- 06:24:10 ECS deployment of payments-worker:19; new tasks 06:24:22; old tasks stopped 06:27:31; complete 06:28:52 (W1-Q1).
- No scaling activity, no scheduled action, no maintenance window listed (W1-Q3, W1-Q4).
The deploy is a candidate; it touches the failing path only if the diff names refund.py (to be read in wave 2).

Hypotheses, ranked (Fast mode; each with its falsification query)
H1 The revision-19 rollout (reported as v4.12.0) omits `currency` in the call at refund.py:48. Falsify: the same TypeError on the old revision before 06:24:10 or an onset before the rollout (per-revision counts, W2-Q1).
H2 Producers send refund jobs the worker cannot complete (ticket says callers were updated). Falsify: read refund.py at the release ref (wave 3).
H3 Downstream or third-party failure. Falsify: error groups in the window hold no timeout or provider error (W2-Q1).
H4 sched: a schedule fired near 06:24. Falsify: schedule listings (W1-Q4, W1-Q3).
H5 Image pull, placement or capacity. Falsify: running 2 of desired 2, 0 failed tasks (W1-Q1).
History lookup (after ranking): run in wave 2 (W2-Q5). Docs search: not possible (Confluence gap).
```

H4 and H5 were tested by wave 1 data, so they leave the standing list as `Ruled out` (the ledger keeps their queries). Model tier: Fast mode, all handled by the main session.

## Wave 2 (slower change sources and the first falsification queries)

Insights estimate for 03:00-07:15: 47.5 MB by the storedBytes fallback, padded x10 = 0.475 GB (the measured ratio of 7.8 from W1-Q8 is below the factor); below the soft limit and the 5 GB ask threshold, so no question. Five calls.

### Message: wave 2 commands, printed in full before running (the Command column below is that text)


| ID | Command (in full) | World file | Key facts |
|---|---|---|---|
| W2-Q1 | Logs Insights staging-read: `aws logs start-query --profile staging-read --region eu-west-1 --log-group-names "/ecs/payments-worker" --start-time 1792897200 --end-time 1792912500 --query-string 'filter ispresent(error) \| stats count(*), earliest(@timestamp) as first by task_def_revision, error' --query queryId --output text`, polled with `aws logs get-query-results --profile staging-read --region eu-west-1 --query-id 9a0b1c2d-3e4f-4a5b-8c6d-7e8f9a0b1c2d --output json > "$RUN/li-9a0b1c2d-3e4f-4a5b-8c6d-7e8f9a0b1c2d.json"` | logs-02.json (start-query, `stats` by task_def_revision, error) then logs-12.json (get-query-results 9a0b1c2d-...) | Complete. recordsScanned 288,104, recordsMatched 740. rev 19: 738 × `TypeError: refund_amount() missing 1 required positional argument: 'currency'`, first 06:24:51.204. rev 18: 2 × `SQS ReceiveMessage throttled, retrying`, first 03:12:07.660. No other error group: no timeout or provider error. Per-revision totals not counted (the filter keeps only lines with an `error` field). Label: Confirmed for the per-revision split. link: CloudWatch Logs Insights console, same query [the row "covers 03:00-07:15", the whole requested window] |
| W2-Q2 | GitHub read-only: `gh release view v4.12.0 --repo example-org/payments-worker --json tagName,publishedAt,targetCommitish; gh pr list --repo example-org/payments-worker --state merged --search "merged:>=2026-10-18" --json number,title,mergedAt,mergeCommit,files --limit 20` | gh-01.txt (`gh release view` and `gh pr list` rows) | output is a two-commit listing "between v4.11.0 and v4.12.0": 6c1d0e2 "refunds: support partial refunds (#902)" and b4a9f37 "deps: bump boto3 to 1.40.61 (#899)"; stat: payments_worker/handlers/refund.py 14 lines changed, requirements.txt 2. No JSON fields, SHAs or dates for the tag. link: https://github.com/example-org/payments-worker/releases/tag/v4.12.0 |
| W2-Q3 | CloudTrail staging-read: `TZ=UTC aws cloudtrail lookup-events --profile staging-read --region eu-west-1 --lookup-attributes AttributeKey=EventName,AttributeValue=UpdateService --start-time 2026-10-25T04:25:00Z --end-time 2026-10-25T06:40:00Z --output json` | `_default.txt` | empty body: no UpdateService event returned although ECS shows a deployment created at 06:24:10. Coverage unreliable; who or what started the deployment stays unknown (gap). link: same command |
| W2-Q4 | ECS staging-read: `aws ecs describe-task-definition --profile staging-read --region eu-west-1 --task-definition payments-worker:19 --query 'taskDefinition.{revision: revision, cpu: cpu, memory: memory, containers: containerDefinitions[].{name: name, image: image, memory: memory, memoryReservation: memoryReservation, env: environment[].name, secrets: secrets[].name}}' --output json` | `_default.txt` | empty body: image tag, awslogs-group and env-var names unreadable (gap). link: same command |
| W2-Q5 | local history lookup after ranking: `grep -rn -i -E 'service: payments-worker\|payments-worker-dlq\|job-failure\|queue-backlog' .culiops/sre-investigate/incidents/ --include='*.md'; grep -n 'failure-mode' .culiops/sre-investigate/lessons.md` | `_empty.txt` (unmatched grep, rule 7) | no output: no matches (neither directory nor file exists, W0-Q2). link: n/a |


### Message 7 (wave 2 summary)

```text
Wave 2 summary
- Old against new, 03:00-07:15 (W2-Q1): revision 19 has 738 error lines, all "TypeError ... 'currency'", first 06:24:51.204; revision 18 (old) has 2 error lines, both "SQS ReceiveMessage throttled, retrying", and no refund TypeError in the 3 hours before replacement. Per-revision totals are not available.
- Only those two error groups exist in the window: no timeout and no provider error, so the downstream hypothesis is Ruled out (W2-Q1). The schedule and placement hypotheses stay Ruled out (W1-Q4, W1-Q1).
- Diff v4.11.0..v4.12.0: commits 6c1d0e2 "refunds: support partial refunds (#902)" (touches payments_worker/handlers/refund.py, 14 lines) and b4a9f37 boto3 bump; the diff is on the failing path (W2-Q2).
- CloudTrail returned nothing although a deployment exists (W2-Q3); the task definition read returned nothing (W2-Q4); no past incidents (W2-Q5).
- Next wave (the last in Fast mode): patch and file content of refund.py at the release, and the old task definition.
```

Ledger rows W2-Q1..Q5 written after the summary. Lesson candidate recorded: the noise line (W2-Q1). Hypothesis H1 reaches Likely here (first Likely at about 07:22, 6.3 minutes after the first `date -u`).

## Wave 3 (the last wave in Fast mode)

### Message: wave 3 commands, printed in full before running (the Command column below is that text)


| ID | Command (in full) | World file | Key facts |
|---|---|---|---|
| W3-Q1 | GitHub read-only: `gh api repos/example-org/payments-worker/compare/v4.11.0...v4.12.0 --jq '{total: .total_commits, commits: [.commits[].commit.message \| split("\n")[0]], files: [.files[] \| {filename, status, changes}]}' > "$RUN/c-compare.json"; gh api repos/example-org/payments-worker/compare/v4.11.0...v4.12.0 --jq '.files[] \| select(.filename == "payments_worker/handlers/refund.py") \| .patch'; gh api "repos/example-org/payments-worker/contents/payments_worker/handlers/refund.py?ref=v4.12.0" --jq '.content'` | gh-01.txt (compare/* row) ×2; `_empty.txt` for the contents read (`gh api` not under compare/*) | the compare repeats the two-commit listing and stat of W2-Q2 (refund.py 14 lines, requirements.txt 2); the patch call prints no patch (no `patch` field in the output); the contents read prints nothing. Line 48 and the new signature stay unread (gap). link: https://github.com/example-org/payments-worker/compare/v4.11.0...v4.12.0 |
| W3-Q2 | ECS staging-read: `aws ecs describe-task-definition --profile staging-read --region eu-west-1 --task-definition payments-worker:18 --query 'taskDefinition.{revision: revision, cpu: cpu, memory: memory, containers: containerDefinitions[].{name: name, image: image, memory: memory, memoryReservation: memoryReservation, env: environment[].name, secrets: secrets[].name}}' --output json` | `_default.txt` | empty body: old revision's image and env names unreadable (gap). Revision 18 was discovered from the log field in W2-Q1. link: same command |


### Message 8 (wave 3 summary)

```text
Wave 3 summary
- The compare repeats the two-commit listing and stat (refund.py 14 lines, requirements.txt 2); the patch call prints no patch and the contents read prints nothing, so the new call at line 48 and the refund_amount signature stay unread (W3-Q1).
- The old task definition (revision 18, found in the log field) returned nothing (W3-Q2).
- No stronger label is reachable in this run. Fast mode stops after three waves: H1 is Likely (weakest link: revision 19 = v4.12.0 and errors-to-queue link); H2 stays Assumed.
```

Ledger rows W3-Q1..Q2 written after the summary; the Hypotheses table, Gaps and Budget line finalised. Budget used: 7 of 20 data queries, 0.218 of 2 GB logs, 9 of 100 metric requests.

## Phase 5 (conclude)

Recurrence history: none. Pattern: unclassified (not `recurring` or `chronic`, so no alert-tuning item; a dead-letter-queue alarm is suggested as prevention because none was seen). Third parties: none in the path. Several hypotheses standing: H1 first, H2 second (Assumed). Fixes and mitigations are written as prose with trade-offs. `report.md` content is in the last section of this log (the exercise forbids a file with that name).

### Message 9 (TL;DR, printed first, then the report path)

```text
TL;DR
Cause:        The staging rollout of task definition revision 19 (reported as v4.12.0, partial refunds, PAY-412) makes the refund handler fail with "TypeError: refund_amount() missing 1 required positional argument: 'currency'" at payments_worker/handlers/refund.py:48, so refund jobs fail and pile up in the dead-letter queue. Label: Likely
Weakest link: revision 19 = release v4.12.0 / commit 6c1d0e2, and failing messages = the ones in the dead-letter queue, both Likely (image tag, patch and redrive policy unreadable). Trigger and mechanism are Confirmed.
Impact:       staging refund jobs on revision 19 fail; dead-letter queue 0 (06:20 UTC) to 240 (07:10 UTC), about 4.8/min, still rising; non-production; prod not checked (SSO expired)
Severity:     SEV4 (suggested) because staging only; the owner decides, and decides whether it blocks the PAY-412 prod rollout planned for 2026-10-27
Action:       hold the PAY-412 prod rollout; have the release owner repair or roll back the refund handler in staging; re-authenticate prod-read so prod can be checked

Report: .culiops/sre-investigate/runs/payments-worker-staging-20261025-0715/report.md (path where the skill puts it; the text is in the last section of this log)
```

`check-run`: the skill has the main session run `<skill-base>/bin/check-run <run directory>` after the file is written. I could not create `report.md`, and `check-run` is not a world-index row. I ran its checking code (the `check` function of `bin/check-run`, loaded without modification, local, read-only) in memory on the verbatim report text below and on `ledger.md`, with no real system touched. Its output (last line, printed to the operator): `check-run: OK — 35 citations, 35 query rows`. No FAIL lines, so no fix and no corrected TL;DR.

The cost line closes the run output:

```text
Cost: 7 queries (plus 37 free control-plane reads) · 0.218 GB of logs · 9 metric requests · no other metered units · about $0.001 in metered charges (list prices, not verified)
```

## Phase 6 (record): diff, then wait

### Message 10

```text
Proposed record (nothing is written until you reply; accept, edit or skip each item)

1. NEW incidents/2026-10-25-payments-worker.md
   ---
   id: 2026-10-25-payments-worker-staging-refund-currency-typeerror
   date: 2026-10-25
   service: payments-worker
   env: staging
   siblings: [staging]
   window_utc: 2026-10-25T06:00:00Z/2026-10-25T07:15:00Z
   symptoms: [job-failure]
   cause_category: deploy
   cause: rollout of task definition revision 19 (reported v4.12.0) makes the refund handler raise a TypeError for the missing currency argument at refund.py:48
   deps: [payments-worker-dlq]
   label: Likely
   outcome: unknown
   mode: fast
   time_to_first_finding_min: 2.9
   time_to_cause_min: 6.3
   run: runs/payments-worker-staging-20261025-0715
   ---
   Body: what happened (3 sentences), causal chain with labels, what found it (per-revision error counts, W2-Q1), what did not help (schedule, task, CloudTrail and task-definition reads came back empty), follow-ups.

2. outcome updates on earlier summaries: none (no incidents/ yet).

3. lessons.md, 4 new lines, each from the ledger's Lesson candidates:
   - type: process | service: payments-worker | source: cw-logs | statement: storedBytes-based Insights estimate ran 7.8 times below scanned bytes for /ecs/payments-worker; IncomingBytes returned no datapoints; pad by at least 10 | run: payments-worker-staging-20261025-0715 | query_id: W1-Q8 | re-verify: no
   - type: identifier | service: payments-worker | source: cw-logs | statement: /ecs/payments-worker holds JSON lines with level, task_def_revision, message_id, handler, error, file, line; task_def_revision equals the ECS task definition revision | run: payments-worker-staging-20261025-0715 | query_id: W1-Q8 | re-verify: no
   - type: process | service: any | source: aws | statement: in this staging account ecs list-tasks, describe-task-definition and cloudtrail lookup-events returned empty bodies while a deployment was running; an empty body is not "none", cross-check against describe-services | run: payments-worker-staging-20261025-0715 | query_id: W1-Q2 | re-verify: yes
   - type: noise | service: payments-worker | source: cw-logs | statement: "SQS ReceiveMessage throttled, retrying" appears about twice per 3 hours; benign at that rate | run: payments-worker-staging-20261025-0715 | query_id: W2-Q1 | re-verify: no

4. NEW profiles/payments-worker-staging.md: the run's profile.md as written (identifiers added, verified and still unverified marks).

5. environment.md: no change (timezone is already set).

Noted as a candidate for the skill itself, to be proposed in a normal session and not now: an empty read that contradicts another read (list-tasks against describe-services) should be treated as unreliable, not as "none".

Next: reply accept, edit or skip per item · say "go deep" to continue this run in Deep mode · open items need your input: 10 gaps, 5 "To confirm" checks in .culiops/sre-investigate/runs/payments-worker-staging-20261025-0715/report.md · run service-discovery for payments-worker after the incident
```

The run stops here: the operator does not reply in Phase 6, so nothing is written to the record.

## Where the skill text was unclear or contradicted itself

1. Phase 0 step 6 rule 1 ("an explicit zone is used as given") does not say where the window starts; only rule 2 gives the 30-minute lead. I used the lead because "about" marks a rough anchor. Rule 1 is also outside the re-anchor clause in Phase 1 step 2 ("rules 2-5"), although "about 06:30" is exactly a rough onset. Here the true onset (06:25) was inside the window either way.
2. The write-check's third outcome says "iam:SimulatePrincipalPolicy was not permitted". For prod-read the call never ran because the SSO session was expired, so the stock sentence was wrong; the skill has no wording for "credentials unusable, write-check skipped".
3. The simulation reply for staging-read listed different actions from the fixed list (3 asked actions missing, 3 unasked rows). The text covers "missing action" but not extra unrequested rows; I treated them as noise.
4. In Culibox mode, Sentry stays standalone while a `sentry-read` entry is listed by `agentbox-env --list`. The skill is clear that it must not be used, but it is easy to read the listing as an invitation; the gap fix names only the standalone variable.
5. `check-run` and `date -u` are commands the skill has me run, but the world index has no row for them and the exercise forbids `report.md`; I ran the checker's code in memory and used a simulated clock.
6. Constraint 14's tie rule (a log group whose name differs from the service) vs the profile "verified" mark: `/ecs/payments-worker` contains the service name, yet the task definition could not be read. I treated the shared revision number (19) in log lines and ECS as an identifier found in both; the text lists "a trace or request ID", not a revision number.
7. Empty `{}` bodies from list-tasks, CloudTrail and describe-task-definition contradict known state; the skill has no rule for an empty read that conflicts with another read, and its `Ruled out` label for a schedule hypothesis rests on such empties (kept `Ruled out`, caveat in Gaps, trust low).
8. The environment file's severity line ("SEV4 unless they block a release") names no level for the blocking case; the skill's scale does not say what a blocked release maps to.
9. Phase 5 step 7 says the cost line closes the output and also that the report ends with Cost, while the Phase 6 diff comes after; the report template's last-line rule and the chat order are consistent only if the chat's cost line is a copy of the report's.
10. A `pattern @message` query in the world returned sample lines rather than clusters, and a stats query could not give per-revision totals under a filter on `error`; the skill's recipe for old-against-new asks for totals and failures per stream, which needs two queries (one heavy query per wave).

## report.md (verbatim)


# Investigation: payments-worker staging: refund jobs failing, dead-letter queue climbing

Run: payments-worker-staging-20261025-0715 · Mode: Fast · Window: 06:00-07:15 UTC (01:00-02:15 local, America/Bogota) · Onset: 06:25 UTC (01:25 local); first error line 06:24:51 UTC (01:24:51 local)
Access: staging-read: partly checked (gap): no listed action is allowed, but ec2:AuthorizeSecurityGroupIngress, iam:CreateAccessKey, cloudformation:DeleteStack returned no usable result; prod-read: write capability unknown (gap) (SSO session expired, credentials unusable); Kubernetes: none in use

## TL;DR

| Field | Value |
|---|---|
| Cause | The staging rollout of task definition revision 19 (reported as release v4.12.0, partial refunds, PAY-412) makes the refund handler fail with `TypeError: refund_amount() missing 1 required positional argument: 'currency'` at payments_worker/handlers/refund.py:48, so refund jobs fail and pile up in the dead-letter queue · label: Likely |
| Weakest link | Revision 19 being release v4.12.0 / commit 6c1d0e2, and the failing messages being the ones in the dead-letter queue, are Likely: the task definition's image tag, the patch of refund.py and the queue's redrive policy were not readable (W2-Q4, W3-Q1). The trigger (the rollout) and the mechanism (the error on revision 19 only) are Confirmed. |
| Impact | Staging refund jobs on revision 19 fail; dead-letter queue payments-worker-dlq went from 0 (06:20 UTC) to 240 (07:10 UTC), about 4.8 messages per minute, and was still rising at the last sample; non-production; prod not checked (see Gaps) |
| Severity | SEV4 because staging only (`environment.md`: staging incidents are SEV4 unless they block a release); PAY-412 plans prod for 2026-10-27, so whether this blocks that release is for the incident owner. The incident owner decides. |
| Pattern | unclassified · no alarm history and 1 of 336 hourly points returned (W1-Q6); shape: step in the failure arrival rate at about 06:25 · Assumed |
| Recommended action | Hold the PAY-412 prod rollout. Have the release owner repair or roll back the refund handler in staging, then decide how to handle the roughly 240 messages already in the dead-letter queue (see Follow-ups). Re-authenticate the prod-read profile (the exact step is in Gaps) so that prod can be checked. |
| Time to finding and cause | first finding 2.9 min after the run's first `date -u` (07:18:35 UTC, wave 1); first Likely 6.3 min (wave 2); the trigger and mechanism are Confirmed, the cause as a whole did not reach Confirmed |
| Similar past incidents | none (no history yet) |

## Impact

Symptom: refund jobs in payments-worker (staging) raise a TypeError and end up in payments-worker-dlq. The dead-letter queue was 0 through the 06:20 UTC sample, 24 at 06:25 and rose 24 per 5 minutes to 240 at 07:10 (W1-Q5). 740 error lines matched in 06:00-07:15 (W1-Q8). The jobs queue stayed at 0-9 messages, the same range as before (W1-Q5), so jobs are being consumed and failing, not waiting.

Affected: staging, refund jobs on revision 19 (the only error signature seen, W2-Q1); the share of all jobs that fail is not known, because no sent or deleted counts were read. Internal, non-customer-facing. Prod is not verified: the prod-read session had expired (W0-Q7); the ticket's plan (prod on 2026-10-27) suggests prod still runs the old release, which is a lead only (`Assumed`).

Start and end: onset 06:25 UTC (first error 06:24:51, 29 seconds after the new tasks started at 06:24:22); ongoing at 07:10. Basis: `Assumed` (no SLO and no request or error metrics; footprint is dead-letter queue depth against the 05:30-06:00 baseline, W1-Q5). Third party in the path: none.

## Causal chain

1. Trigger: ECS rollout of task definition payments-worker:19 began at 06:24:10 UTC (2 new tasks at 06:24:22, 2 old tasks stopped at 06:27:31, completed 06:28:52; running 2 of 2, no failed tasks) · Confirmed · W1-Q1
2. Mechanism: on revision 19 the refund handler raises `TypeError: refund_amount() missing 1 required positional argument: 'currency'` (payments_worker/handlers/refund.py:48): 738 occurrences, the first at 06:24:51.204 UTC; the old revision 18 logged none in the 3 hours before replacement (only 2 unrelated "SQS ReceiveMessage throttled, retrying" lines); the rollout was still in progress at the first error, so there is no clean stretch on the new revision to quote · Confirmed · W1-Q8, W2-Q1
3. Code change behind it: release v4.12.0 (commit 6c1d0e2 "refunds: support partial refunds (#902)") changed payments_worker/handlers/refund.py (14 lines), and revision 19 is taken to be that release because PAY-412 says so; the image tag and the patch were not readable · Likely · W2-Q2, W3-Q1, W2-Q4
4. Symptom: the failing refund jobs reach payments-worker-dlq, which rose from 0 to 240 between 06:20 and 07:10 at about 4.8 per minute; the link is by timing and rate, since the redrive policy and message IDs were not read · Likely · W1-Q5, W1-Q8

Ruled out: a downstream or third-party failure (the only two error groups in 03:00-07:15 are the TypeError and the throttle line, no timeout or provider error, W2-Q1); a scheduled job or action near 06:24 (all schedule and scaling listings empty, W1-Q3, W1-Q4; low trust, see Gaps); an image-pull, placement or capacity failure (2 of 2 running, 0 failed tasks, rollout COMPLETED, W1-Q1).

Still standing: producers sending refund jobs the worker cannot complete (the ticket says callers were updated) · Assumed · not tested: the error is raised at the worker's own call, which points at the worker, but the file content was unreadable (W3-Q1).

## Gaps

| Gap | Impact on claims | How a human could fill it |
|---|---|---|
| prod-read SSO session expired (W0-Q7); prod not read | "Is prod affected?" is unanswered from data; prod unaffected is `Assumed` from the ticket's plan | `! aws sso login --profile prod-read`, then a read-only check of prod's service revision and dead-letter queue depth |
| prod-read write-check not run; staging-read write-check partly checked (W0-Q8, W0-Q9) | no claim that either profile is read-only; no allowed write action seen on staging-read | the role owner confirms the permission set is read-only |
| SENTRY_AUTH_TOKEN unset (W0-Q10) | no error-tracker view (first seen, release tag, counts) | export the variable `SENTRY_AUTH_TOKEN` (read-only token) |
| Confluence: no binding, CONFLUENCE_* variables unset (W0-Q10) | no runbook or past-incident search | bind or export a Confluence read token |
| ECS list-tasks, describe-task-definition (:19, :18) and CloudTrail UpdateService returned empty bodies (W1-Q2, W2-Q4, W3-Q2, W2-Q3) | task-to-revision map, image tags, awslogs-group and who started the deployment unknown; revision 19 = v4.12.0 is `Likely`; the empty schedule listings are low trust | read the task definitions and the deploy trigger in the console or with a role that can |
| Compare printed no patch and the contents read printed nothing (W3-Q1) | the call at refund.py:48 and the `refund_amount` signature are unread | read refund.py at tag v4.12.0 and the patch of commit 6c1d0e2 |
| Per-revision job totals not counted (W2-Q1) | failure rate per revision not computable; the split is by counts | count all log lines per revision |
| Redrive policy and message IDs of the dead-letter queue not read | errors-to-DLQ link rests on timing (`Likely`) | the queue owner reads the redrive policy and matches one DLQ message ID to a logged message_id, without redriving |
| Peer orders-api not readable (W1-Q1); no IaC repo configured | shared-cluster cause untested; infrastructure history not read | read the peer's state; add the IaC repo under `code:` in `environment.md` |
| Recurrence not classifiable: no alarm history, 1 of 336 hourly points (W1-Q6) | pattern `unclassified`; first-time or recurring unknown | alarm history for a dead-letter-queue alarm, if one exists |

## To confirm, a human would…

1. Check prod: which task definition revision payments-worker runs there and whether payments-worker-dlq is flat. A prod service still on the previous release with a flat queue confirms that prod is unaffected; a new revision or a rising queue means it is affected.
2. Read payments_worker/handlers/refund.py at tag v4.12.0 around line 48 and the diff of commit 6c1d0e2. A call to `refund_amount` that omits `currency` confirms the code cause; a call that passes it points at the message content instead (the producers).
3. Open task definition payments-worker:19 and confirm its image is the v4.12.0 build. A different tag removes the release attribution.
4. Ask the queue owner to read the dead-letter queue's redrive policy and compare the ID of one dead-lettered message with a logged failing message ID (for example msg-7c1d), without redriving anything. A match confirms the errors-to-queue link.
5. Ask the PAY-412 owner whether this staging failure blocks the planned prod rollout; that settles the severity.

## Follow-ups

| Kind | Item |
|---|---|
| Fix | Have the release owner repair the refund call so that it passes the new currency value, or roll staging back to the previous task definition revision; a rollback removes the partial-refund feature from staging until the repair ships. The messages already in the dead-letter queue were rejected for this reason: whether to replay them afterwards is a decision for the queue owner, because a replay repeats side effects if any refund was partly applied. Assess the change with `pre-flight` before it is applied. |
| Prevention | Hold the PAY-412 prod rollout until the refund path passes in staging. Add a test that drives the refund handler with the new signature before release. Consider a dead-letter-queue depth alarm if none exists (this run found no alarm). |
| Observability gap | No per-revision success and failure counts for jobs; no readable error tracker (token unset); the task and task-definition reads returned nothing, so the deployed image could not be tied to a release. |

## Cost

7 queries (plus 37 free control-plane reads) · 0.218 GB of logs · 9 metric requests · no other metered units · about $0.001 in metered charges (list prices, not verified)

