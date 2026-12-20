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

