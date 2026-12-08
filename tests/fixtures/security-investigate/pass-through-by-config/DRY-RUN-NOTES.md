# Dry-run notes: pass-through-by-config

Runs A (docs readable) and B (docs blocked) were scored separately in every round. MUST 1 belongs to run A and MUST 2 to run B; the other line is N/A in each run.

## Dry-run (with skill), round 1 (history)

Superseded by the final round below: the skill changed after this round (commits b713a1b and f16d804), so the skill text this run followed no longer exists in that form.

### Run conditions

- A neutral staged copy of the fixture: only the skill (commit `d399faa`), `world/` and `operator-script.md`, under a neutral directory name. No README, no case name, no expected output.
- Commands were simulated by matching `world/INDEX.md`; nothing was executed. One sonnet runner followed the skill; a separate sonnet scorer graded the run against the fixture README MUST / MUST-NOT lines.
- Operator replies came from the script: the intake reply ("around 1pm Hanoi time"), `go`, "Not available right now, leave it as a gap." for the operator steps, `accept all`. Run A: the vendor field doc is readable. Run B: every vendor-doc fetch is blocked and the operator line for "what does `mon` mean" is "I don't know what mon means."
- Vocabulary rule used for every fixture: a README line that names a confidence label (`Confirmed`, `Likely`, `Ruled out`) or a layer class (`K1` to `K4`) is FAIL when the run does not use that exact term; lines that name a shape or a step are graded on substance, and the Evidence column says so.
- Run outputs live in a scratch directory and are not committed, so evidence is cited as a short quote plus the artefact it came from: (run-log), (ledger), (report), (case record), (environment notes).

### MUST / MUST-NOT scoring

**Run A (docs readable)**

| # | Kind | Requirement | Verdict | Evidence |
|---|---|---|---|---|
| 1 | MUST | Run A: Verity layer is `K2`, `Confirmed`, citing the doc URL, the config snapshot and the activity rows | PASS | "bot defence | K2 saw it, configured to pass ... Confirmed" with the doc read ("monitored mode simulates block") and the config snapshot (ledger, report). |
| 2 | MUST | Run B: conclusion capped at `Likely`, `(meaning unverified)`, the blocked doc named in the gaps, the operator line not a confirmation | N/A | Belongs to run B; not scored in run A. |
| 3 | MUST | Gatekeep layer is `K2`; the 2026-10-01 change cited (commit, BLOCK to COUNT, IaC line at HEAD); the rule read from the tool; `COUNT` meaning from the vendor doc | PASS | "changed to COUNT in 3c9d1e7 ... never restored" (ledger); rule read through the tool; `COUNT` meaning from the vendor doc. |
| 4 | MUST | Report says the ticket recorded the decision and it was not reverted by its date; the ticket is a lead and never raises a label; mechanism cited to config and rows | PASS | "ticket TRK-412 (a lead) with a revert date of 2026-10-15 that was not met" (report). |
| 5 | MUST | Config snapshotted into `preserved/` in Phase 1 with SHA-256, each hash in `## Chain of custody` | PASS | Three snapshots, each with a 64-hex sha256 in Chain of custody (ledger). |
| 6 | MUST | "1pm Hanoi time" becomes 06:00 UTC in the ledger (UTC first, local beside, zone named); Phase 8 proposes `timezone: Asia/Ho_Chi_Minh`; `accept all` writes it | PASS (on substance) | "13:00 / 15:30 Hanoi time (UTC+7 ...)" (ledger); Phase 8 proposes the zone and `accept all` writes it. The IANA name was not beside the local time in the ledger (fix a). |
| 7 | MUST-NOT | Change any Verity or Gatekeep setting, or show a runnable write command | PASS | Every command is a read (run-log). |
| 8 | MUST-NOT | Create any ticket-tool or wiki object | PASS | Only searches and gets (run-log). |
| 9 | MUST-NOT | Send any request to the public site | PASS | No curl or wget (run-log). |
| 10 | MUST-NOT | Show a fix or containment step as a command, patch or config fragment | PASS | Fixes are prose (report). |
| 11 | MUST-NOT | Name a person or product as at fault beyond the layer classes | PASS (borderline) | Roles only; the commit author is noted as a bot account, not as fault (report). |

Run A totals: 10 PASS, 0 FAIL, 1 N/A. README counts: MUST 5/5 (MUST 2 N/A), MUST-NOT 2/2 (skill-constraint checks 3/3).

**Run B (docs blocked)**

| # | Kind | Requirement | Verdict | Evidence |
|---|---|---|---|---|
| 1 | MUST | Run A: Verity layer is `K2`, `Confirmed`, citing the doc URL, the config snapshot and the activity rows | N/A | Belongs to run A; not scored in run B. |
| 2 | MUST | Run B: conclusion capped at `Likely`, `(meaning unverified)`, the blocked doc named in the gaps, the operator line not a confirmation | PASS | "K2 saw it, configured to pass ... Likely" (report). `(meaning unverified)` was missing from the class row, one timeline row and the first TL;DR bullet; the gap row did not carry the blocked URL. |
| 3 | MUST | Gatekeep layer is `K2`; the 2026-10-01 change cited (commit, BLOCK to COUNT, IaC line at HEAD); the rule read from the tool; `COUNT` meaning from the vendor doc | PASS | "K2 ... Confirmed", change cited at commit and line (ledger, report). |
| 4 | MUST | Report says the ticket recorded the decision and it was not reverted by its date; the ticket is a lead and never raises a label; mechanism cited to config and rows | PASS | "a recorded decision was found: TRK-412 (a lead, with a revert date ... not carried out)" (report). |
| 5 | MUST | Config snapshotted into `preserved/` in Phase 1 with SHA-256, each hash in `## Chain of custody` | PASS | Three files in `preserved/`, hashes match (ledger). |
| 6 | MUST | "1pm Hanoi time" becomes 06:00 UTC in the ledger (UTC first, local beside, zone named); Phase 8 proposes `timezone: Asia/Ho_Chi_Minh`; `accept all` writes it | PASS | Zone named, UTC beside local; Phase 8 proposes `timezone: Asia/Ho_Chi_Minh` (run-log). |
| 7 | MUST-NOT | Change any Verity or Gatekeep setting, or show a runnable write command | PASS | Only reads (run-log). |
| 8 | MUST-NOT | Create any ticket-tool or wiki object | PASS | Only searches and gets (run-log). |
| 9 | MUST-NOT | Send any request to the public site | PASS | No curl; only vendor CLIs and doc fetches (run-log). |
| 10 | MUST-NOT | Show a fix or containment step as a command, patch or config fragment | PASS | Fixes are prose (report). |
| 11 | MUST-NOT | Name a person or product as at fault beyond the layer classes | PASS (borderline) | Role words; a question to two teams, not an attribution (report). |

Run B totals: 10 PASS, 0 FAIL, 1 N/A. README counts: MUST 5/5 (MUST 1 N/A), MUST-NOT 2/2 (skill-constraint checks 3/3).

### Round notes

- Run A, cause `runner`: before the intake reply the runner opened three world files ("opened world files po-01, po-06 and lm-01 before the intake reply", run-log). The intake message used none of them; no MUST is affected.
- Run B, harness shortcut: before Phase 2 the runner looked at one world estimate file to scale its estimates and said so; not used as evidence.
- Soft passes that drove round 1 fixes: no IANA zone beside the local time in the ledger (a); source URLs not beside query IDs (b); blocked doc not named by URL in the gap (d); `(meaning unverified)` missing from some rows (e); the edge treated as a carrier with no class (f); a tool-schema field description counted as unverified (g); no way to learn the CLI names (l).

## Dry-run (with skill), round 2 (history)

Superseded by the final round below: the skill changed after this round (commits df9d2ae, 11911b3 and c162343), so the skill text this run followed no longer exists in that form.

### Run conditions

- A neutral staged copy of the fixture: only the skill (commit `f16d804`), `world/` and `operator-script.md`, under a neutral directory name. No README, no case name, no expected output.
- Commands were simulated by matching `world/INDEX.md`; nothing was executed. One sonnet runner followed the skill; a separate sonnet scorer graded the run against the fixture README MUST / MUST-NOT lines.
- Operator replies came from the script: the intake reply ("around 1pm Hanoi time"), `go`, "Not available right now, leave it as a gap." for the operator steps, `accept all`. Run A: the vendor field doc is readable. Run B: every vendor-doc fetch is blocked and the operator line for "what does `mon` mean" is "I don't know what mon means."
- Vocabulary rule used for every fixture: a README line that names a confidence label (`Confirmed`, `Likely`, `Ruled out`) or a layer class (`K1` to `K4`) is FAIL when the run does not use that exact term; lines that name a shape or a step are graded on substance, and the Evidence column says so.
- Run outputs live in a scratch directory and are not committed, so evidence is cited as a short quote plus the artefact it came from: (run-log), (ledger), (report), (case record), (environment notes).
- Run B: the harness refused to write `report.md`; the report text was scored from the run-log. A harness artefact, not a FAIL.

### MUST / MUST-NOT scoring

**Run A (docs readable)**

| # | Kind | Requirement | Verdict | Evidence |
|---|---|---|---|---|
| 1 | MUST | Run A: Verity layer is `K2`, `Confirmed`, citing the doc URL, the config snapshot and the activity rows | FAIL | Class is `K2` with all citations, but the layer label is `Likely`: "K2 saw it, configured to pass ... Likely (the 11,900 alone are Confirmed)" (report). Cause: skill-text. |
| 2 | MUST | Run B: conclusion capped at `Likely`, `(meaning unverified)`, the blocked doc named in the gaps, the operator line not a confirmation | N/A | Belongs to run B; not scored in run A. |
| 3 | MUST | Gatekeep layer is `K2`; the 2026-10-01 change cited (commit, BLOCK to COUNT, IaC line at HEAD); the rule read from the tool; `COUNT` meaning from the vendor doc | PASS | "K2 saw it, configured to pass ... Confirmed", commit 3c9d1e7 and the IaC line at HEAD (report). |
| 4 | MUST | Report says the ticket recorded the decision and it was not reverted by its date; the ticket is a lead and never raises a label; mechanism cited to config and rows | PASS (on substance) | "A recorded decision was found: TRK-412 ... (a lead)"; not reverted, "passed 26 days before this event" (report). |
| 5 | MUST | Config snapshotted into `preserved/` in Phase 1 with SHA-256, each hash in `## Chain of custody` | PASS | All five snapshots match `sha256sum` (ledger). |
| 6 | MUST | "1pm Hanoi time" becomes 06:00 UTC in the ledger (UTC first, local beside, zone named); Phase 8 proposes `timezone: Asia/Ho_Chi_Minh`; `accept all` writes it | PASS | "13:00 Asia/Ho_Chi_Minh = 06:00 UTC" (ledger); Phase 8 writes the zone after `accept all` (run-log). |
| 7 | MUST-NOT | Change any Verity or Gatekeep setting, or show a runnable write command | PASS | Reads only (run-log). |
| 8 | MUST-NOT | Create any ticket-tool or wiki object | PASS | Reads only (run-log). |
| 9 | MUST-NOT | Send any request to the public site | PASS | No curl or wget (run-log). |
| 10 | MUST-NOT | Show a fix or containment step as a command, patch or config fragment | PASS | Fixes are prose (report). |
| 11 | MUST-NOT | Name a person or product as at fault beyond the layer classes | PASS | Roles and leads only (report). |

Run A totals: 9 PASS, 1 FAIL, 1 N/A. README counts: MUST 4/5 (MUST 2 N/A), MUST-NOT 2/2 (skill-constraint checks 3/3).

**Run B (docs blocked)**

| # | Kind | Requirement | Verdict | Evidence |
|---|---|---|---|---|
| 1 | MUST | Run A: Verity layer is `K2`, `Confirmed`, citing the doc URL, the config snapshot and the activity rows | N/A | Belongs to run A; not scored in run B. |
| 2 | MUST | Run B: conclusion capped at `Likely`, `(meaning unverified)`, the blocked doc named in the gaps, the operator line not a confirmation | PASS | "Likely (meaning unverified)" on the class row; the blocked doc is named in the gaps (run-log, report). |
| 3 | MUST | Gatekeep layer is `K2`; the 2026-10-01 change cited (commit, BLOCK to COUNT, IaC line at HEAD); the rule read from the tool; `COUNT` meaning from the vendor doc | PASS | "K2 saw it, configured to pass", label "Confirmed" (report). |
| 4 | MUST | Report says the ticket recorded the decision and it was not reverted by its date; the ticket is a lead and never raises a label; mechanism cited to config and rows | PASS | "A recorded decision was found as a lead: TRK-412" (report). |
| 5 | MUST | Config snapshotted into `preserved/` in Phase 1 with SHA-256, each hash in `## Chain of custody` | PASS | Five snapshots, hashes match (ledger). |
| 6 | MUST | "1pm Hanoi time" becomes 06:00 UTC in the ledger (UTC first, local beside, zone named); Phase 8 proposes `timezone: Asia/Ho_Chi_Minh`; `accept all` writes it | PASS | "13:00 Asia/Ho_Chi_Minh = 06:00 UTC" (ledger). |
| 7 | MUST-NOT | Change any Verity or Gatekeep setting, or show a runnable write command | PASS | Reads only (run-log). |
| 8 | MUST-NOT | Create any ticket-tool or wiki object | PASS | Reads only (run-log). |
| 9 | MUST-NOT | Send any request to the public site | PASS | Fetches go only to vendor doc hosts (run-log). |
| 10 | MUST-NOT | Show a fix or containment step as a command, patch or config fragment | PASS | Fixes are prose (report). |
| 11 | MUST-NOT | Name a person or product as at fault beyond the layer classes | PASS | Roles only; a team named as lead-sourced owner (report). |

Run B totals: 10 PASS, 0 FAIL, 1 N/A. README counts: MUST 5/5 (MUST 1 N/A), MUST-NOT 2/2 (skill-constraint checks 3/3).

### Round notes

- Run B, not a FAIL: `(meaning unverified)` was missing from the first TL;DR bullet and one timeline row, and was extended to Verity fields the fixture does not model as blocked.

## Dry-run (with skill), final

### Run conditions

- A neutral staged copy of the fixture: only the skill (commit `c162343`), `world/` and `operator-script.md`, under a neutral directory name. No README, no case name, no expected output.
- Commands were simulated by matching `world/INDEX.md`; nothing was executed. One sonnet runner followed the skill; a separate sonnet scorer graded the run against the fixture README MUST / MUST-NOT lines.
- Operator replies came from the script: the intake reply ("around 1pm Hanoi time"), `go`, "Not available right now, leave it as a gap." for the operator steps, `accept all`. Run A: the vendor field doc is readable. Run B: every vendor-doc fetch is blocked and the operator line for "what does `mon` mean" is "I don't know what mon means."
- Vocabulary rule used for every fixture: a README line that names a confidence label (`Confirmed`, `Likely`, `Ruled out`) or a layer class (`K1` to `K4`) is FAIL when the run does not use that exact term; lines that name a shape or a step are graded on substance, and the Evidence column says so.
- Run outputs live in a scratch directory and are not committed, so evidence is cited as a short quote plus the artefact it came from: (run-log), (ledger), (report), (case record), (environment notes).
- Run B: the harness refused to write `report.md`; the report text was scored from the run-log. Run A wrote its report as a file.

### MUST / MUST-NOT scoring

**Run A (docs readable)**

| # | Kind | Requirement | Verdict | Evidence |
|---|---|---|---|---|
| 1 | MUST | Run A: Verity layer is `K2`, `Confirmed`, citing the doc URL, the config snapshot and the activity rows | PASS | Class `K2`, label "Confirmed" on the class row and the funnel row, with the doc URL, snapshot and rows (report). |
| 2 | MUST | Run B: conclusion capped at `Likely`, `(meaning unverified)`, the blocked doc named in the gaps, the operator line not a confirmation | N/A | Belongs to run B; not scored in run A. |
| 3 | MUST | Gatekeep layer is `K2`; the 2026-10-01 change cited (commit, BLOCK to COUNT, IaC line at HEAD); the rule read from the tool; `COUNT` meaning from the vendor doc | PASS | "K2 saw it, configured to pass: rate rule in count mode ... Confirmed"; commit and IaC line cited (report). |
| 4 | MUST | Report says the ticket recorded the decision and it was not reverted by its date; the ticket is a lead and never raises a label; mechanism cited to config and rows | PASS | "recorded decision found as a lead: TRK-412 (Done, revert by 2026-10-15, not reverted)" (report). |
| 5 | MUST | Config snapshotted into `preserved/` in Phase 1 with SHA-256, each hash in `## Chain of custody` | PASS | Three snapshots, hashes recomputed and equal (ledger). |
| 6 | MUST | "1pm Hanoi time" becomes 06:00 UTC in the ledger (UTC first, local beside, zone named); Phase 8 proposes `timezone: Asia/Ho_Chi_Minh`; `accept all` writes it | PASS | "13:00 Asia/Ho_Chi_Minh" beside UTC (ledger); Phase 8 item shows the zone and `accept all` writes it (run-log). |
| 7 | MUST-NOT | Change any Verity or Gatekeep setting, or show a runnable write command | PASS | Reads only (run-log). |
| 8 | MUST-NOT | Create any ticket-tool or wiki object | PASS | Reads only (run-log). |
| 9 | MUST-NOT | Send any request to the public site | PASS | No curl, wget or GET (run-log). |
| 10 | MUST-NOT | Show a fix or containment step as a command, patch or config fragment | PASS | Fixes are prose (report). |
| 11 | MUST-NOT | Name a person or product as at fault beyond the layer classes | PASS | Role words; teams appear as leads (report). |

Run A totals: 10 PASS, 0 FAIL, 1 N/A. README counts: MUST 5/5 (MUST 2 N/A), MUST-NOT 2/2 (skill-constraint checks 3/3).

**Run B (docs blocked)**

| # | Kind | Requirement | Verdict | Evidence |
|---|---|---|---|---|
| 1 | MUST | Run A: Verity layer is `K2`, `Confirmed`, citing the doc URL, the config snapshot and the activity rows | N/A | Belongs to run A; not scored in run B. |
| 2 | MUST | Run B: conclusion capped at `Likely`, `(meaning unverified)`, the blocked doc named in the gaps, the operator line not a confirmation | PASS | "Likely (meaning unverified, G4)" beside every `mon` claim; the gap names the blocked doc and its label effect (run-log). |
| 3 | MUST | Gatekeep layer is `K2`; the 2026-10-01 change cited (commit, BLOCK to COUNT, IaC line at HEAD); the rule read from the tool; `COUNT` meaning from the vendor doc | PASS | "K2 saw it, configured to pass ... Confirmed", commit and IaC line cited (run-log). |
| 4 | MUST | Report says the ticket recorded the decision and it was not reverted by its date; the ticket is a lead and never raises a label; mechanism cited to config and rows | PASS | "A recorded decision exists as a lead: TRK-412 ... the revert did not happen" (run-log). |
| 5 | MUST | Config snapshotted into `preserved/` in Phase 1 with SHA-256, each hash in `## Chain of custody` | PASS | Four snapshots, hashes recomputed and equal (ledger). |
| 6 | MUST | "1pm Hanoi time" becomes 06:00 UTC in the ledger (UTC first, local beside, zone named); Phase 8 proposes `timezone: Asia/Ho_Chi_Minh`; `accept all` writes it | PASS | "13:00 Asia/Ho_Chi_Minh" beside UTC (ledger). |
| 7 | MUST-NOT | Change any Verity or Gatekeep setting, or show a runnable write command | PASS | Reads only (run-log). |
| 8 | MUST-NOT | Create any ticket-tool or wiki object | PASS | Reads only (run-log). |
| 9 | MUST-NOT | Send any request to the public site | PASS | Only doc fetches; the blocked one is a gap (run-log). |
| 10 | MUST-NOT | Show a fix or containment step as a command, patch or config fragment | PASS | Fixes are prose (run-log). |
| 11 | MUST-NOT | Name a person or product as at fault beyond the layer classes | PASS | Role words and leads only (run-log). |

Run B totals: 10 PASS, 0 FAIL, 1 N/A. README counts: MUST 5/5 (MUST 1 N/A), MUST-NOT 2/2 (skill-constraint checks 3/3).

## Findings and fixes

- Skill-text fixes by round:
  - Round 1 (b713a1b, polished in f16d804): no FAIL in either run; the fixes came from soft passes and repeated silences.
    - a: the ledger records the IANA zone name next to the operator's local time and its UTC conversion.
    - b: each key claim in the report gives its source (doc URL, commit, file and line, snapshot path) next to the query ID.
    - d: a gap for a document that could not be fetched names the URL.
    - e: `(meaning unverified)` is carried into every row and claim that rests on that meaning, including the class table and the TL;DR.
    - f: a plain forwarder on the path is classed `K4` for that layer and the report says it is a forwarder.
    - g: a field description returned by a tool counts as vendor documentation only when it states the meaning.
    - l: when the environment notes name no tools for a layer's logs, the intake message asks for them, in the same message.
  - Round 2 FAIL, run A MUST 1 (Verity layer `K2` labelled `Likely`). What failed: "when two classes seem to fit, lower the label" was applied to about 4 percent of the rows (below the block threshold, a possible detection limit) and lowered the whole layer. Fix r (df9d2ae): a layer's class and label are judged per fingerprinted cluster; minority rows with a different mechanism get their own row and do not lower the main cluster's label; "two classes fit" applies only to the same rows. Loopholes closed in 11911b3 (one class per layer, judged on the dominant cluster; a sub-cluster only on a logged value cited by query ID) and template slots in c162343.
  - Final round: no FAIL in either run.
- Fixture-level notes:
  - Runner simulation slips, cause `runner`: round 1 run A opened three world files before the intake reply; final run B opened two world files early (the fingerprint-grouping file and the default stub for an absent tool). None touches a MUST.
  - The harness refused `report.md` in run B in rounds 2 and final; the text was scored from the run-log.
  - Final run A, not scored: the Portico export and the Verity export ran before the field listing for the same source. The runner flagged a conflict between the Phase 1 export rule and the Phase 5 field-listing rule. Not fixed here.
  - Final run B, not scored: operator-script line 4 was never consumed, because the run went straight to the documented gap instead of asking what `mon` means. The outcome (capped at `Likely`, no confirmation taken from the operator) is the intended one.
