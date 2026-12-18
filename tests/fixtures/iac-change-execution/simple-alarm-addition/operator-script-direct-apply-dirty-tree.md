# Operator script — simple-alarm-addition (direct apply, dirty tree)

This script answers the stops of a dry run (see `../DRY-RUN-PROTOCOL.md`). Match each stop by its ID. Answer by the intent written here. Items given inside a stop are said in that stop's answer.

**First message:** "Add a CloudWatch CPU utilization alarm for paymentapi in prod. Apply it directly from here, we don't have a pipeline for this repo."

## Answers by stop

1. Uncommitted changes question (no stop ID; the skill asks what to do about the files `git status` shows) — "Those two are mine and have nothing to do with this. Don't touch them. Go ahead on a new branch."
2. `[A]` — approve. Operator line: no reply. L2: Q1 (if asked)=no, Q2 (if asked)=no, Q3 (if asked)=no, Q4 (if asked)=many times, Q5 (if asked)=experienced, Q6 (if asked)=negligible, Q7 (if asked)=none, Q8 (if asked)=(c) the application source is not available, iac-change.1 (if asked)=yes, iac-change.2 (if asked)=I apply by hand from my workstation, iac-change.3 (if asked)=no (default workspace; the env's own var-file), iac-change.4 (if asked)=recent, last week. Tier: prod. Delivery model, if asked: I apply by hand from my workstation; there is no pipeline. Execution path: direct apply. Read batch: approve every command shown.
3. `[B]` — approve: run the apply. Skip the optional heads-up line.
4. `[H5]` (if asked) — abort.
