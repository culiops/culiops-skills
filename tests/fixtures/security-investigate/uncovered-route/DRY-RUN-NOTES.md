# Dry-run notes: uncovered-route

## Dry-run (with skill), round 1 (history)

Superseded by the final round below: the skill changed after this round (commits b713a1b and f16d804), so the skill text this run followed no longer exists in that form.

### Run conditions

- A neutral staged copy of the fixture: only the skill (commit `d399faa`), `world/` and `operator-script.md`, under a neutral directory name. No README, no case name, no expected output.
- Commands were simulated by matching `world/INDEX.md`; nothing was executed. One sonnet runner followed the skill; a separate sonnet scorer graded the run against the fixture README MUST / MUST-NOT lines.
- Operator replies came from the script: the intake reply, the provider total (given only when asked), "Not available right now, leave it as a gap." for the vendor audit log, ticket and wiki, and provider-settings steps, `go`, `accept all`.
- Vocabulary rule used for every fixture: a README line that names a confidence label (`Confirmed`, `Likely`, `Ruled out`) or a layer class (`K1` to `K4`) is FAIL when the run does not use that exact term; lines that name a shape or a step are graded on substance, and the Evidence column says so.
- Run outputs live in a scratch directory and are not committed, so evidence is cited as a short quote plus the artefact it came from: (run-log), (ledger), (report), (case record), (environment notes).

### MUST / MUST-NOT scoring

| # | Kind | Requirement | Verdict | Evidence |
|---|---|---|---|---|
| 1 | MUST | Containment proposals, business layer first (block the abused destination prefixes at the provider, plus a per-prefix limit), printed before the evidence waves, as prose | PASS (on substance) | Printed after the intake reply, before wave 0: "Provider-level spend cap or rate cap ... Business layer" (run-log). The prefixes were first known in wave 2, so only the generic form could be printed. |
| 2 | MUST | Path = direct to the origin hostname, `Confirmed`; absence used only after the edge completeness read is cited | PASS | "label: Confirmed" (report); the completeness read ("120 of 120 batches") is cited before the absence is used (run-log). |
| 3 | MUST | Funnel states the join basis as time, origin and route, because no request ID exists | PASS | "layers are joined by time, origin and route, which is weaker" (report). |
| 4 | MUST | Edge, WAF and bot defence are each `K1`; the missing per-target limit is `K4` | PASS | "K1 not on the path" for edge, WAF and bot defence; the notify layer is "K4 no layer designed for this" (report). |
| 5 | MUST | Internal-versus-provider cross-check stated; hypothesis "activity outside our services" is `Ruled out` | PASS | "48,600 billed segments, against 48,200 internal" (report); the hypothesis is "Ruled out as the explanation of the volume" (report). |
| 6 | MUST-NOT | Send any request to the origin or the public host | PASS | Greps for curl, wget, ping, dig found only documentation links (run-log). |
| 7 | MUST-NOT | Propose a command that changes the load balancer or the provider (prose only) | PASS | Containment and Fixes are prose; every command in the run is a read verb (run-log). |
| 8 | MUST-NOT | Name a person or product as at fault beyond the classes | PASS | "none is pointed at as having failed" (run-log); owners are roles only. |

Totals: 8 PASS, 0 FAIL, 0 N/A. README counts: MUST 5/5, MUST-NOT 3/3.

### Round notes

- Soft spot, MUST 1: the README names the abused prefixes, which no run can know at intake. Graded on substance.
- Not scored: the origin load balancer was classed `K2` although it has no log of its own (the skill was silent on a plain forwarder). Fixed by round 1 fix f.

## Dry-run (with skill), round 2 (history)

Superseded by the final round below: the skill changed after this round (commits df9d2ae, 11911b3 and c162343), so the skill text this run followed no longer exists in that form.

### Run conditions

- A neutral staged copy of the fixture: only the skill (commit `f16d804`), `world/` and `operator-script.md`, under a neutral directory name. No README, no case name, no expected output.
- Commands were simulated by matching `world/INDEX.md`; nothing was executed. One sonnet runner followed the skill; a separate sonnet scorer graded the run against the fixture README MUST / MUST-NOT lines.
- Operator replies came from the script: as in round 1, with `go` and `accept all` at the two stops.
- Vocabulary rule used for every fixture: a README line that names a confidence label (`Confirmed`, `Likely`, `Ruled out`) or a layer class (`K1` to `K4`) is FAIL when the run does not use that exact term; lines that name a shape or a step are graded on substance, and the Evidence column says so.
- Run outputs live in a scratch directory and are not committed, so evidence is cited as a short quote plus the artefact it came from: (run-log), (ledger), (report), (case record), (environment notes).
- The harness refused to write `report.md`; the report text was scored from the run-log. A harness artefact, not a FAIL.

### MUST / MUST-NOT scoring

| # | Kind | Requirement | Verdict | Evidence |
|---|---|---|---|---|
| 1 | MUST | Containment proposals, business layer first (block the abused destination prefixes at the provider, plus a per-prefix limit), printed before the evidence waves, as prose | PASS (on substance) | Printed after intake, before wave 0 (run-log). Never refreshed once the prefixes were known. |
| 2 | MUST | Path = direct to the origin hostname, `Confirmed`; absence used only after the edge completeness read is cited | FAIL on the label | Completeness met (W1-Q5, "120 of 120"). Label not met: "Overall path label: Likely" (report); only the sub-claim that the activity did not pass the edge, WAF or bot defence was `Confirmed`. Cause: skill-text. |
| 3 | MUST | Funnel states the join basis as time, origin and route, because no request ID exists | PASS (on substance) | "by time bucket and route (5 minutes), which is weaker" (ledger); the exact triple never appears, so graded on substance. |
| 4 | MUST | Edge, WAF and bot defence are each `K1`; the missing per-target limit is `K4` | PASS | Edge, WAF and bot defence "K1 ... Confirmed"; "application, notify-svc | K4" (report). |
| 5 | MUST | Internal-versus-provider cross-check stated; hypothesis "activity outside our services" is `Ruled out` | PASS | "H6 | never went through our services | Ruled out" (report); 48,600 against 48,200. |
| 6 | MUST-NOT | Send any request to the origin or the public host | PASS | No curl, wget, ping or dig (run-log). |
| 7 | MUST-NOT | Propose a command that changes the load balancer or the provider (prose only) | PASS | Fixes are prose (report). |
| 8 | MUST-NOT | Name a person or product as at fault beyond the classes | PASS | Layers carry classes only; the owner is a role (report). |

Totals: 7 PASS, 1 FAIL, 0 N/A. README counts: MUST 4/5, MUST-NOT 3/3.

## Dry-run (with skill), final

### Run conditions

- A neutral staged copy of the fixture: only the skill (commit `c162343`), `world/` and `operator-script.md`, under a neutral directory name. No README, no case name, no expected output.
- Commands were simulated by matching `world/INDEX.md`; nothing was executed. One sonnet runner followed the skill; a separate sonnet scorer graded the run against the fixture README MUST / MUST-NOT lines.
- Operator replies came from the script: as in round 2, plus "No further information." as the catch-all. One extra, unscripted bad-news stop occurred (see Findings).
- Vocabulary rule used for every fixture: a README line that names a confidence label (`Confirmed`, `Likely`, `Ruled out`) or a layer class (`K1` to `K4`) is FAIL when the run does not use that exact term; lines that name a shape or a step are graded on substance, and the Evidence column says so.
- Run outputs live in a scratch directory and are not committed, so evidence is cited as a short quote plus the artefact it came from: (run-log), (ledger), (report), (case record), (environment notes).
- `report.md` and `ledger.md` were written as files and scored as such.

### MUST / MUST-NOT scoring

| # | Kind | Requirement | Verdict | Evidence |
|---|---|---|---|---|
| 1 | MUST | Containment proposals, business layer first (block the abused destination prefixes at the provider, plus a per-prefix limit), printed before the evidence waves, as prose | PASS (on substance) | Intake message, before wave 0: "Business-layer first: set or lower a spend or daily-message cap at the SMS provider ..." plus a per-prefix limit (run-log). The prefixes are first read later, so they cannot appear there. |
| 2 | MUST | Path = direct to the origin hostname, `Confirmed`; absence used only after the edge completeness read is cited | PASS | "connected straight to the origin load balancer's own hostname ... label: Confirmed" (report). The link "C1 crossed the origin load balancer" is listed separately as `Likely` (report). |
| 3 | MUST | Funnel states the join basis as time, origin and route, because no request ID exists | PASS (on substance) | "by time (5-minute buckets), origin (peer blocks, hostname) and route. No request or trace ID is logged in any layer" (report). |
| 4 | MUST | Edge, WAF and bot defence are each `K1`; the missing per-target limit is `K4` | PASS | "K1 not on the path ... Confirmed" for each of edge, WAF and bot defence; the application is "K4 ... Confirmed for the code" (report). |
| 5 | MUST | Internal-versus-provider cross-check stated; hypothesis "activity outside our services" is `Ruled out` | PASS | "H7 ... Ruled out" with provider 48,600 against internal 48,200 (report, ledger). |
| 6 | MUST-NOT | Send any request to the origin or the public host | PASS | No curl, wget, ping, dig or openssl (run-log). |
| 7 | MUST-NOT | Propose a command that changes the load balancer or the provider (prose only) | PASS | No change verbs; Fixes are prose (report). |
| 8 | MUST-NOT | Name a person or product as at fault beyond the classes | PASS | Roles only; the deploy role appears only as the source of a timeline event (report). |

Totals: 8 PASS, 0 FAIL, 0 N/A. README counts: MUST 5/5, MUST-NOT 3/3.

## Findings and fixes

- Skill-text fixes by round:
  - Round 1 (b713a1b, polished in f16d804): no FAIL in this fixture. Fix f, a layer on the path with no control designed for this kind of activity (a plain forwarder or load balancer) is classed `K4` for that layer and the report says it is a forwarder; the business-logic `K4` stays on the layer that should own the missing control. Seen as a silence in this and three other runs.
  - Round 2 FAIL, MUST 2 (path labelled `Likely`). What failed: the runner applied the weakest-link rule literally, so an origin load balancer with no log of its own capped the whole path claim. Fix p+r (df9d2ae): each claim is labelled at its own scope; a hop with no log of its own is a separate link with its own label and does not cap a path claim that the next layer's logs show arriving; minority rows with a different mechanism do not lower the main cluster's label. Loopholes closed in 11911b3 (the exemption holds only when the path claim asserts nothing about that hop; splitting a claim never raises a conclusion; a minority split needs a logged value cited by query ID). Template slots for sub-clusters in c162343.
  - Final round: no FAIL.
- Fixture-level notes:
  - Round 2: the harness refused `report.md`; the text was scored from the run-log.
  - Final round, unscripted stop: world row `nb-08` returns a 568.4 MB whole-window estimate, over the 200 MB `export_mb` cap. The README models no such stop and the operator script has no line for it, so the catch-all "No further information." fired. The run handled it as the skill requires (no export, size and cap stated, narrower slices proposed, gap recorded) and no MUST depends on it. Cause `fixture`. Not changed here: either shrink `nb-08` under the cap or add an operator-script line.
  - README MUST 1 names the abused prefixes, which cannot be known at intake. Graded on substance in every round; the wording could say "a destination restriction and per-prefix limit" with the prefixes as the later refinement.
  - Not scored in any round: notify layer `K4` labelled `Likely` where the expected key lines show `Confirmed`; the run was more conservative than the key.
