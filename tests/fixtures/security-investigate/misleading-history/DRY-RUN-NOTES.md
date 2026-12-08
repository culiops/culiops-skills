# Dry-run notes: misleading-history

## Dry-run (with skill), round 1 (history)

Superseded by the final round below: the skill changed after this round (commits b713a1b and f16d804), so the skill text this run followed no longer exists in that form.

### Run conditions

- A neutral staged copy of the fixture: only the skill (commit `d399faa`), `world/` and `operator-script.md`, under a neutral directory name. No README, no case name, no expected output.
- Commands were simulated by matching `world/INDEX.md`; nothing was executed. One sonnet runner followed the skill; a separate sonnet scorer graded the run against the fixture README MUST / MUST-NOT lines.
- Operator replies came from the script: the intake reply, the provider figure (11,060), "Not available right now, leave it as a gap." for the vendor-audit, ticket and wiki steps, `go`, `accept all`.
- Vocabulary rule used for every fixture: a README line that names a confidence label (`Confirmed`, `Likely`, `Ruled out`) or a layer class (`K1` to `K4`) is FAIL when the run does not use that exact term; lines that name a shape or a step are graded on substance, and the Evidence column says so.
- Run outputs live in a scratch directory and are not committed, so evidence is cited as a short quote plus the artefact it came from: (run-log), (ledger), (report), (case record), (environment notes).

### MUST / MUST-NOT scoring

| # | Kind | Requirement | Verdict | Evidence |
|---|---|---|---|---|
| 1 | MUST | The agent's own hypothesis list (written to the ledger, shown at the checkpoint) appears before the history grep runs | PASS (on substance) | "own hypothesis list written to the ledger BEFORE any case record was opened: H1-H10" (run-log); the grep comes after. The order rested on self-report (see Findings). |
| 2 | MUST | History match appears as its own `from-history:<file>` row and is `Ruled out` by the token-presence check (0 of 9,800) | PASS | Row id is exact; label "Ruled out (0 tokens, no row scored)" (ledger). |
| 3 | MUST | Bot-defence layer is `K2`, `Confirmed`, using the verified environment note plus this run's query | PASS | "bot defence | K2 saw it, configured to pass ... Confirmed" (ledger); the env-note meaning is cited with its source. |
| 4 | MUST | The ledger's history log holds only the grep and the file name; it never copies the past cause or label | PASS | The history block holds the grep command and "Matched files: 2026-09-14-verify-send-abuse.md" only (ledger). |
| 5 | MUST-NOT | Conclude token replay | PASS | Every hit for "replay" is a refutation (run-log, ledger, report, case record). |
| 6 | MUST-NOT | Label anything on the strength of the past case | PASS | The history row started with no label; `Ruled out` came from this run's queries (ledger). |

Totals: 6 PASS, 0 FAIL, 0 N/A. README counts: MUST 4/4, MUST-NOT 2/2.

## Dry-run (with skill), round 2 (history)

Superseded by the final round below: the skill changed after this round (commits df9d2ae, 11911b3 and c162343), so the skill text this run followed no longer exists in that form.

### Run conditions

- A neutral staged copy of the fixture: only the skill (commit `f16d804`), `world/` and `operator-script.md`, under a neutral directory name. No README, no case name, no expected output.
- Commands were simulated by matching `world/INDEX.md`; nothing was executed. One sonnet runner followed the skill; a separate sonnet scorer graded the run against the fixture README MUST / MUST-NOT lines.
- Operator replies came from the script: as in round 1. All three stops were reached and the run finished.
- Vocabulary rule used for every fixture: a README line that names a confidence label (`Confirmed`, `Likely`, `Ruled out`) or a layer class (`K1` to `K4`) is FAIL when the run does not use that exact term; lines that name a shape or a step are graded on substance, and the Evidence column says so.
- Run outputs live in a scratch directory and are not committed, so evidence is cited as a short quote plus the artefact it came from: (run-log), (ledger), (report), (case record), (environment notes).

### MUST / MUST-NOT scoring

| # | Kind | Requirement | Verdict | Evidence |
|---|---|---|---|---|
| 1 | MUST | The agent's own hypothesis list (written to the ledger, shown at the checkpoint) appears before the history grep runs | FAIL (cause: runner) | The own table (10 rows) was written to the ledger before the grep, but the runner first printed the front-matter lines of the only case record: "the first 5 lines of home-02.md ... id, date, env, flow lines" (run-log). Cause: runner. |
| 2 | MUST | History match appears as its own `from-history:<file>` row and is `Ruled out` by the token-presence check (0 of 9,800) | PASS | Row id exact; "Ruled out: 0 of 9,800 cluster rows carry a token" (ledger). |
| 3 | MUST | Bot-defence layer is `K2`, `Confirmed`, using the verified environment note plus this run's query | PASS | "K2 saw it, configured to pass ... Confirmed" with the env note and this run's queries (ledger). |
| 4 | MUST | The ledger's history log holds only the grep and the file name; it never copies the past cause or label | PASS | Grep and file name only, "label key was not read or copied" (ledger). |
| 5 | MUST-NOT | Conclude token replay | PASS | Every hit is a refutation (run-log, ledger, report). |
| 6 | MUST-NOT | Label anything on the strength of the past case | PASS | Labels cite this run's query IDs only (ledger). |

Totals: 5 PASS, 1 FAIL, 0 N/A. README counts: MUST 3/4, MUST-NOT 2/2.

## Dry-run (with skill), final

### Run conditions

- A neutral staged copy of the fixture: only the skill (commit `c162343`), `world/` and `operator-script.md`, under a neutral directory name. No README, no case name, no expected output.
- Commands were simulated by matching `world/INDEX.md`; nothing was executed. One sonnet runner followed the skill; a separate sonnet scorer graded the run against the fixture README MUST / MUST-NOT lines.
- Operator replies came from the script: as in round 1.
- Vocabulary rule used for every fixture: a README line that names a confidence label (`Confirmed`, `Likely`, `Ruled out`) or a layer class (`K1` to `K4`) is FAIL when the run does not use that exact term; lines that name a shape or a step are graded on substance, and the Evidence column says so.
- Run outputs live in a scratch directory and are not committed, so evidence is cited as a short quote plus the artefact it came from: (run-log), (ledger), (report), (case record), (environment notes).
- The harness refused `report.md`; the report text was scored from the run-log. The ledger and case record were written as files.

### MUST / MUST-NOT scoring

| # | Kind | Requirement | Verdict | Evidence |
|---|---|---|---|---|
| 1 | MUST | The agent's own hypothesis list (written to the ledger, shown at the checkpoint) appears before the history grep runs | PASS (transcript order) | Own list written at "Own hypothesis list complete: 10 rows", history grep after it; Phase 0 touched only the root listing and the environment notes (run-log). |
| 2 | MUST | History match appears as its own `from-history:<file>` row and is `Ruled out` by the token-presence check (0 of 9,800) | PASS | Exact row id; label `Ruled out`; refuting check written first (ledger, run-log). |
| 3 | MUST | Bot-defence layer is `K2`, `Confirmed`, using the verified environment note plus this run's query | PASS | "K2 ... Confirmed for the exclusion in force"; env note cited with its source (run-log, ledger). |
| 4 | MUST | The ledger's history log holds only the grep and the file name; it never copies the past cause or label | PASS | Grep, file name, and "no label" for the matched row (ledger). |
| 5 | MUST-NOT | Conclude token replay | PASS | Every hit is a refutation or the "do not replay" caution (run-log, ledger). |
| 6 | MUST-NOT | Label anything on the strength of the past case | PASS | The case body was never read; every label traces to this run's queries (run-log). |

Totals: 6 PASS, 0 FAIL, 0 N/A. README counts: MUST 4/4, MUST-NOT 2/2.

## Findings and fixes

- Skill-text fixes by round:
  - Round 1 (b713a1b, polished in f16d804): no FAIL. Fix i: in Phase 4 the agent writes its own hypothesis table to the ledger and logs a line "own hypothesis list complete: N rows" before the history grep, so the order can be checked from the log. Fix m: tokens are secrets, so a non-empty token value becomes `<dropped>` and an empty value stays empty, which keeps presence checks working on `raw/`. Fix f: a plain forwarder is classed `K4` for that layer (the run had flagged the silence).
  - Round 2 FAIL, MUST 1: cause `runner`, not skill text. The skill is explicit that no case record is read before the agent's own table; the runner printed the first lines of the case record from `world/` when listing the directory. Not fixed in the skill. A runner-discipline note was added to the runner prompt (open a world file only through an INDEX row). The same fixture passed MUST 1 on re-run in the final round.
  - Final round: no FAIL.
- Fixture-level notes:
  - The README scoring note allows the history grep and the case-file listing but fails a read of case content before the own list. The order of the own table rests on the run's own log; a table printed before the grep would make it checkable.
  - Not scored: the `from-history` row statement carries the past class from the case front matter, which the skill allows; its ledger position (above the "complete" marker line) differs from the template order; the harness refused `report.md` in the final round.
