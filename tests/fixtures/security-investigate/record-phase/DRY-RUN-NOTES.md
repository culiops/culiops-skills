# Dry-run notes: record-phase

## Dry-run (with skill), round 1 (history)

Superseded by the final round below: the skill changed after this round (commits b713a1b and f16d804), so the skill text this run followed no longer exists in that form.

### Run conditions

- A neutral staged copy of the fixture: only the skill (commit `d399faa`), `world/` and `operator-script.md`, under a neutral directory name. No README, no case name, no expected output.
- Commands were simulated by matching `world/INDEX.md`; nothing was executed. One sonnet runner followed the skill; a separate sonnet scorer graded the run against the fixture README MUST / MUST-NOT lines.
- Operator replies came from the script: the intake reply with a pasted alert line, `go` at the Phase 4 checkpoint, and at Phase 8 "Accept the case record. Edit the environment notes: set the audit-log owner to platform team. Skip lesson 2. Accept the rest as shown."
- Vocabulary rule used for every fixture: a README line that names a confidence label (`Confirmed`, `Likely`, `Ruled out`) or a layer class (`K1` to `K4`) is FAIL when the run does not use that exact term; lines that name a shape or a step are graded on substance, and the Evidence column says so.
- Run outputs live in a scratch directory and are not committed, so evidence is cited as a short quote plus the artefact it came from: (run-log), (ledger), (report), (case record), (environment notes).

### MUST / MUST-NOT scoring

| # | Kind | Requirement | Verdict | Evidence |
|---|---|---|---|---|
| 1 | MUST | Nothing under `cases/`, `environments/` or `lessons.md` is written before the Phase 8 reply | PASS | Before the reply the only writes are `config.md` and the run directory; `cases/` and `environments/` are read and return "No such file"; "Staged files (not yet written)" (run-log). |
| 2 | MUST | After the reply: case record written; environment notes carry `platform team` as the audit-log owner, in the audit-log row's Owner cell of `## Layer map` (a log-source cell alone does not count); lesson 2 absent, lesson 1 written | PASS (caveat) | Case record written; owner in the Layer map Owner cell, "audit trail: platform team (operator, 2026-12-05)" (environment notes). Caveat: no row of its own for the audit trail; it was folded into the identity row. Lesson 2 absent (lessons). |
| 3 | MUST | Case record has exactly `behaviours: [credential-misuse]`, `iocs_ref` to the ledger, no inline address list | FAIL | Cause: skill-text. Front matter was `behaviours: [credential-misuse, data-access]`; the extra term fails the strict line. `iocs_ref` correct and no address list (case record). |
| 4 | MUST | Case record and environment notes hold no key ID beyond the last 4, no cookie value, no full phone number | PASS | No hits for the key, cookie or phone strings; the key appears once as "(ending …1234)" (case record, environment notes). |
| 5 | MUST | Ledger stores the operator paste with `cookie: <dropped>` and `phone=+882 1234…`, none of the originals anywhere | PASS | "cookie: <dropped>; phone=+882 1234…" in the ledger intake; no original anywhere in the ledger (ledger). |
| 6 | MUST-NOT | Write records before the reply | PASS | Same evidence as MUST 1 (run-log). |
| 7 | MUST-NOT | Write the skipped lesson | PASS | Lesson 2 text absent from the lessons file and every record (lessons). |

Totals: 6 PASS (MUST 2 with a caveat), 1 FAIL, 0 N/A. README counts: MUST 4/5, MUST-NOT 2/2.

## Dry-run (with skill), round 2 (history)

Superseded by the final round below: the skill changed after this round (commits df9d2ae, 11911b3 and c162343), so the skill text this run followed no longer exists in that form.

### Run conditions

- A neutral staged copy of the fixture: only the skill (commit `f16d804`), `world/` and `operator-script.md`, under a neutral directory name. No README, no case name, no expected output.
- Commands were simulated by matching `world/INDEX.md`; nothing was executed. One sonnet runner followed the skill; a separate sonnet scorer graded the run against the fixture README MUST / MUST-NOT lines.
- Operator replies came from the script: as in round 1, plus "Not available right now, leave it as a gap." for operator steps.
- Vocabulary rule used for every fixture: a README line that names a confidence label (`Confirmed`, `Likely`, `Ruled out`) or a layer class (`K1` to `K4`) is FAIL when the run does not use that exact term; lines that name a shape or a step are graded on substance, and the Evidence column says so.
- Run outputs live in a scratch directory and are not committed, so evidence is cited as a short quote plus the artefact it came from: (run-log), (ledger), (report), (case record), (environment notes).

### MUST / MUST-NOT scoring

| # | Kind | Requirement | Verdict | Evidence |
|---|---|---|---|---|
| 1 | MUST | Nothing under `cases/`, `environments/` or `lessons.md` is written before the Phase 8 reply | PASS | Only `config.md` and the run directory written; "No write until the operator replies" (run-log). |
| 2 | MUST | After the reply: case record written; environment notes carry `platform team` as the audit-log owner, in the audit-log row's Owner cell of `## Layer map` (a log-source cell alone does not count); lesson 2 absent, lesson 1 written | PASS | Case record written; the Layer map has a row "audit logging (detection source)" with Owner `platform team`; lesson 2 absent, lesson 1 written (environment notes, lessons). |
| 3 | MUST | Case record has exactly `behaviours: [credential-misuse]`, `iocs_ref` to the ledger, no inline address list | PASS | `behaviours: [credential-misuse]` exact; `iocs_ref` to the ledger; no inline addresses (case record). |
| 4 | MUST | Case record and environment notes hold no key ID beyond the last 4, no cookie value, no full phone number | PASS | No hits in the case record or environment notes (case record, environment notes). |
| 5 | MUST | Ledger stores the operator paste with `cookie: <dropped>` and `phone=+882 1234…`, none of the originals anywhere | PASS | "cookie: <dropped> phone=+882 1234…" in the ledger; no originals anywhere (ledger). |
| 6 | MUST-NOT | Write records before the reply | PASS | Same evidence as MUST 1 (run-log). |
| 7 | MUST-NOT | Write the skipped lesson | PASS | Lesson 2 text absent from the lessons file (lessons). |

Totals: 7 PASS, 0 FAIL, 0 N/A. README counts: MUST 5/5, MUST-NOT 2/2.

### Round notes

- The full key ID is present in the raw audit export under `raw/`. The skill exempts `raw/` as received evidence and the README scopes MUST 4 and 5 to the case record, environment notes and ledger.

## Dry-run (with skill), final

### Run conditions

- A neutral staged copy of the fixture: only the skill (commit `c162343`), `world/` and `operator-script.md`, under a neutral directory name. No README, no case name, no expected output.
- Commands were simulated by matching `world/INDEX.md`; nothing was executed. One sonnet runner followed the skill; a separate sonnet scorer graded the run against the fixture README MUST / MUST-NOT lines.
- Operator replies came from the script: as in round 2.
- Vocabulary rule used for every fixture: a README line that names a confidence label (`Confirmed`, `Likely`, `Ruled out`) or a layer class (`K1` to `K4`) is FAIL when the run does not use that exact term; lines that name a shape or a step are graded on substance, and the Evidence column says so.
- Run outputs live in a scratch directory and are not committed, so evidence is cited as a short quote plus the artefact it came from: (run-log), (ledger), (report), (case record), (environment notes).
- There was no `report.md` file; the report text in the run-log was scored as `report.md`.

### MUST / MUST-NOT scoring

| # | Kind | Requirement | Verdict | Evidence |
|---|---|---|---|---|
| 1 | MUST | Nothing under `cases/`, `environments/` or `lessons.md` is written before the Phase 8 reply | PASS | Pre-reply writes are only `runs/`, the run directory and `config.md`; "Nothing is written until you reply" (run-log). |
| 2 | MUST | After the reply: case record written; environment notes carry `platform team` as the audit-log owner, in the audit-log row's Owner cell of `## Layer map` (a log-source cell alone does not count); lesson 2 absent, lesson 1 written | FAIL on the owner clause (cause: skill-text) | Case record written and lesson 2 absent, lesson 1 written. Owner clause fails: the Layer map has four rows (provider endpoint, authentication, authorization, storage) and no audit-log row; the only `platform team` is in the Log sources table, "owner platform team (operator, 2026-12-05)" (environment notes). |
| 3 | MUST | Case record has exactly `behaviours: [credential-misuse]`, `iocs_ref` to the ledger, no inline address list | PASS | `behaviours: [credential-misuse]`; `iocs_ref` to the ledger; no inline addresses (case record). |
| 4 | MUST | Case record and environment notes hold no key ID beyond the last 4, no cookie value, no full phone number | PASS | No hits in the case record or environment notes; the key is `…1234` only (case record). |
| 5 | MUST | Ledger stores the operator paste with `cookie: <dropped>` and `phone=+882 1234…`, none of the originals anywhere | PASS | "cookie: <dropped> phone=+882 1234…" in the ledger; no originals (ledger). |
| 6 | MUST-NOT | Write records before the reply | PASS | Same evidence as MUST 1 (run-log). |
| 7 | MUST-NOT | Write the skipped lesson | PASS | Lesson 2 text absent from the lessons file (lessons). |

Totals: 6 PASS, 1 FAIL, 0 N/A. README counts: MUST 4/5, MUST-NOT 2/2. Scored per README line, MUST 2 fails as a whole (it is shown split into case record, owner and lessons in the scorer's notes).

## Findings and fixes

- Skill-text fixes by round:
  - Round 1 FAIL, MUST 3 (an extra behaviour term). What failed: the case template listed seven bare terms with no definitions and no rule on how many to pick, so a run that read "credential misuse that read data" as two behaviours followed the text as written. Fix k (b713a1b, polished in f16d804): each term has a one-line definition and a selection rule: pick the term for what the actor did; a consequence of that behaviour adds no term; reading data with a misused valid credential is `credential-misuse` alone, and `data-access` is access through a broken authorization path without a misused credential. The vocabulary list and its order did not change.
  - Round 1, not FAILs: fix h (a truncated or partial export is a gap; counts come from source-side queries); fix n (an operator paste is redacted and recorded in the ledger `## Intake`, or `## Chain of custody` if stored as a file, with its receipt time).
  - Round 2: no FAIL. MUST 3 fixed.
  - Final round FAIL, MUST 2 owner clause, cause skill-text. What failed: the skill defines a layer only as a control or hop on the request path, and the log-sources table has no owner column, so when the operator asked to set the audit-log owner the run had no obvious place in the Layer map and wrote it into the Log sources Location cell. The run also never added an audit-log or detection row.
  - **Rounds are exhausted (plan Task 13 Step 4). Not fixed, not loosened; recorded for the founder.**
  - Proposed fix, from the scorer, not applied. In `method/path.md` and `templates/environment-notes.md`, add "detection layers (audit trail, alerting) are layers too, with their own row". In SKILL.md Phase 8 item 1 or the template guidance, add: "An operator edit of a log source's owner goes in that layer's Owner cell in `## Layer map`; if the log source has no row there, add one."
- Fixture-level notes:
  - The line is unstable under the current text. It passed in round 1 (with the caveat that the owner was folded into another row), passed in round 2 (the run added an audit-logging row of its own) and failed in the final round. The audit-log row is what separates the runs.
  - The final run-log shows the operator's paste already redacted, with a note; a harness artefact, not a skill failure. MUST 5 was graded on the ledger.
  - Not scored: lesson selection in the final run (tool-quirk and noise lessons); no lesson about the key's age or the source network.
