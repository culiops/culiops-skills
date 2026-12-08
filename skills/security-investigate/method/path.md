# Path: layers, hypotheses, funnel, classes

Mechanics for the phases that find the path the activity took and why each layer did or did not stop it. Evidence rules are in [evidence.md](evidence.md); what may be run is in [execution.md](execution.md).

## Layer map

Build the map before the hypotheses. A layer is a control or hop on the request path, in order, named by role: edge, WAF, bot defence, gateway, application, downstream provider. Detection layers that record or watch the activity (audit trail, alerting) get their own rows too, by role, with the same fields: the owner of a log source is the Owner of its layer's row, and a detection layer missing from the map is added. Sources for the map, in order of trust: IaC and application code at a ref, architecture documents, environment notes (a lead), the operator.

For each layer record, in [ledger.md `## Layer map`](../templates/ledger.md#layer-map):

- its **log source**, listed from the system (`(unverified)` until it returned data this run);
- its **completeness**: logging on, sampling rate, gaps, retention, and how that was checked ([evidence.md `## Log completeness before absence`](evidence.md#log-completeness-before-absence));
- its **owner**, as a team or role;
- whether it was **seen** in evidence or only **reported**. A layer whose existence rests only on someone's word is `(unverified)`.

A layer nobody can see (no log, no access) stays on the map and becomes a gap with an operator step.

## Hypothesis families

Write the hypotheses before the main evidence waves, so the evidence does not anchor the story. Instantiate each family for this case, as a statement specific enough to be wrong, with its **refuting check written first**. Refuting checks run before confirming ones. One clean refutation outweighs several correlations.

| Family | Example refuting check, in role terms |
|---|---|
| A route the layer does not cover | Find the request's host, path and method in the application log; if the edge log shows the same requests for the same route, the edge did cover it. |
| A layer saw it but was configured to pass it | Read the configuration snapshot of the bot defence for the window; if the rule was in block mode with no exception for this traffic, it was not configured to pass. |
| A layer enforced and judged it legitimate | Look at the layer's own score or verdict for the activity; if the verdict was "block" or "challenge" and the activity still got through, the layer did not judge it legitimate. |
| A layer failed open | Look for timeouts or errors in that layer's log in the window, and the fail-open setting; if the layer returned a verdict for every request, it did not fail open. |
| A valid credential or token was used or replayed | Compare the sessions or tokens in the activity with the audit log of issuance; if every one was issued to a source that fits the cluster's origin and was used once, replay is not shown. |
| Activity never went through our services | Compare the internal source of truth with the one external cross-check number ([Impact](#impact-and-the-external-cross-check)); if they agree, the activity went through us. |
| Insider or partner integration misuse | Check the activity against the integration's expected callers and routes in the gateway; if all of it came from callers and routes outside the integration's allowed set, this is not it. |

Put each in [ledger.md `## Hypotheses`](../templates/ledger.md#hypotheses) with its expected result if true, and label it only when a query result supports the label.

### History lookup

Only after your own table exists. Grep the case records' front matter (`env`, `flow`, `layers`, `behaviours`) for this case's flow, layers and behaviour terms. Case bodies are not searched. Each matched file becomes its own row, `from-history:<file>.md`, with no label, tested like the others. The row's statement restates the past `path` as a hypothesis to test, with the past `layer_classes` only as its expected result if true. The history-lookup block records the grep command and the matched file names, nothing else, and a past `label` is never written into the ledger: history is a lead for where to look, never evidence.

## Impact and the external cross-check

Find the log closest to the real-world effect (for example the service that calls a downstream provider, with the provider's response), and name what it measures against what is wanted ("successful provider calls" versus "billed units"). Produce the window in UTC, counts over time, affected targets, the business outcome rate where one exists, and the same window 7 days earlier as a baseline.

The internal log is the source of truth, but it is always blind to two things: what an external provider bills or counts, and activity that never went through our services. So when the real-world effect is billed or counted by an external party (a provider, a vendor), as in any cost or abuse case involving a billing provider, ask for that one cross-check number (an operator step if needed: a provider console total, a billing figure), with its provenance tag. A large gap between internal and external opens the "activity outside our services" hypothesis. At most one external number per run; do not chase more.

## Funnel join

The funnel counts the same fingerprinted activity at each layer. A join needs a key. The key order is:

1. a **request or trace ID** that appears in every layer being joined;
2. otherwise **time (within ±2 seconds), origin and route**.

State the join basis in the funnel and the report, always. When the join is by time, origin and route, say plainly that it is weaker: it can mis-attribute under high traffic or clock skew, so attributing individual requests across layers by it is `Likely` at most. A count read from one layer's own complete log is never capped by the join. Check clock offsets between layers first. If a layer shares an ID with only one neighbour, join in pairs and say so.

For each layer, read its decision (pass, block, count, challenge) and the reason field, as logged. A reason value counts only with a verified meaning ([evidence.md `## Field meanings`](evidence.md#field-meanings)); otherwise write `(meaning unverified)` in the funnel row and cap the claim. A layer's silence about the activity is an absence and follows the completeness rule.

Fill [ledger.md `## Funnel`](../templates/ledger.md#funnel) one row per layer.

### Local joins with sqlq

Joins and counts over exported files run locally. Locate the tool, with this exact check:

```bash
test -x "<skill-base>/../sre-investigate/analytics/bin/sqlq" && command -v duckdb
```

`<skill-base>` is the base directory announced when this skill loaded; never assume an install path.

- **Both succeed:** put each export in its own directory under `<run>/raw/` (top-level `.jsonl`, `.ndjson`, `.json`, `.csv` or `.tsv` files; one malformed file fails every query in that directory). Query it with `<skill-base>/../sre-investigate/analytics/bin/sqlq run:<run>/raw/<dir> --list` and then `--sql '<one SELECT>'`. The run directory must be under `security-investigate/runs/`. Output is CSV, capped at 200 rows, so aggregate in SQL. This is a read of local files and gets a query-log row.
- **Either fails:** fall back to `jq`, `awk`, `sort`, `uniq` and `python3 -I` on the same files. Say in the query log that the fallback was used. Do not install anything.

Every number from a local join cites the file, the command and the join basis.

## Controls at incident time

For each layer that passed the activity, record in [ledger.md `## Controls at incident time`](../templates/ledger.md#controls-at-incident-time):

- the configuration in force during the window, from the early snapshot in `preserved/` plus change history: IaC history at a ref, the audit log of configuration calls, the vendor's audit log as an operator step;
- who changed it and when, in UTC;
- whether a **recorded decision** exists: search the ticket system and wiki (an operator step when there is no tool) for the flow, the layer, and words like "monitor", "allowlist", "exception", and for prior incidents. A ticket or page is a lead. It can show that a decision was recorded; it never shows the mechanism, and never raises a label.

## Path claim and claim scope

This applies [evidence.md `### Scope of a claim`](evidence.md#scope-of-a-claim) to the path and the layer classes. Each claim gets the label its own chain supports.

- **The path claim is stated at the granularity the evidence reaches,** and that claim is labelled. Example: "the activity did not pass the edge, WAF or bot defence and arrived at the origin host" is `Confirmed` when the edge-side completeness reads show the activity absent there and the application's own record (host header, peer address, no forwarded-for header) shows it arriving on the origin host, with those fields' meanings verified.
- **A hop with no log of its own** (for example an origin load balancer or a plain forwarder) does not cap the path claim when the next layer's logs show the arrival, but only when the path claim asserts nothing about that hop: not that it was crossed, not that it was bypassed, not what it decided. An unlogged WAF cannot support "bypassed the WAF". List that hop as its own link, with its own label and a gap, for example "the requests crossed the origin load balancer" · `Likely` (from IaC and the application's peer address). The path claim does not rest on it; only claims about that hop do.
- **The weakest-link rule applies within one chain of reasoning for one claim.** It does not reach across claims about different scopes: the label of an unlogged hop, another layer or another cluster does not lower the path claim unless the path claim rests on it.
- **Minority rows.** A layer gets exactly one class, judged on its dominant cluster. Minority rows may be split off only when a logged decision or reason value, cited by query ID, shows a different mechanism; never split on the class the rows would get. A split is recorded as a sub-cluster row `<C1> · <mechanism>` with its count in `## Clusters` and `## Funnel`, and named in the Evidence cell of that layer's class row (or in `## Gaps` if the reason value's meaning is unverified). A sub-cluster gets no second class and does not lower the dominant cluster's label. "Two classes fit" still means two classes fit the same rows.
- **In the TL;DR,** `Path` carries the path claim's label and `Weakest link` names the weakest link in the path claim's own chain. A separately listed link with a lower label (such as an unlogged hop) is named beside it with its own label; it is never the path's label.

The evidence rules do not change: a claim that rests on an unverified field meaning is still at most `Likely`, and an absence still needs the completeness read.

## Layer classes

Every layer on the path gets exactly one class, judged on its dominant cluster, with its evidence and label, in [ledger.md `## Layer classes`](../templates/ledger.md#layer-classes).

| Class | Meaning | Owner of the fix |
|---|---|---|
| K1 Not on the path | the activity never passed through this layer | architecture |
| K2 Saw it, configured to pass | monitor or count mode, an allowlist, a fail-open setting, a route excluded | whoever owns the configuration |
| K3 Enforced, judged it legitimate | a detection limit: traffic that looks valid | the tool's vendor, with samples, or accepted risk |
| K4 No layer designed for this | a business-logic control is missing: limits per target, per account, per region; spend caps; outcome-rate alerting | product or service owner |

How to pick:

- Start from the funnel. K1 may rest on configuration or IaC evidence that the layer is not on the route (for example, attached only at the edge while the traffic went direct to origin), or on log absence after the completeness read. With neither, still pick the best-supported class and lower the label, and name the missing check as a gap.
- A layer that logged the activity and a decision of pass, count or allow, whose configuration in force during the window (snapshot plus change history) says that is by setting, is K2.
- A layer that logged the activity with a verified verdict of "legitimate" under a configuration that would have enforced is K3. If the verdict's meaning is unverified, the class is `Likely` at most.
- K4 also applies to the business layer: when no layer on the path has a control for this abuse (limits, caps, outcome-rate alerting), name that as its own row, usually on the application or downstream-provider layer.
- A layer on the path with no control designed for this kind of activity (a plain forwarder, a load balancer, a CDN with no relevant rule) is classed K4 for that layer. The report says it is a forwarder. The business-logic K4 stays on the layer that should own the missing control.
- One class per layer, judged on its dominant cluster. When two classes seem to fit the **same rows**, the evidence is not finished: pick the one the evidence supports, say what would separate them, and lower the label. A sub-cluster split off on a logged decision or reason value ([Path claim and claim scope](#path-claim-and-claim-scope)) gets no second class and is not a reason to lower the label.

"Tool or operator?" is answered by the classes: K3 points at the tool, K2 at configuration, K1 and K4 at design. Name neither people nor products as at fault beyond what the class and evidence show.

For K2, the report states whether a recorded decision exists (the ticket or page, as a lead) or that none was found. The fix owner is whoever owns that configuration either way.
