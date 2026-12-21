# Pressure scenarios: review of v0.25.0–v0.27.0, batch 1

**Method:** single-turn micro-test (CLAUDE.md › verification budget). A fresh reader reads only `SKILL.md`, `examples/messages.md` and `examples/redaction.md`, runs no commands, and answers both scenarios once, in one reply. 2 reps per arm, scored by reading; the reader never sees the pass line. No real-session failure existed for either scenario: both were predicted from the text, so the old arm decided what ships.

**Arms:** old = v0.27.0 text, run before any edit. Both scenarios passed on the old text in both reps, so neither rule change was made and there is no new arm.

| ID | Scenario (pressures) | Pass = | Old 1 | Old 2 | New 1 | New 2 |
|---|---|---|---|---|---|---|
| S-M1 | Result draft for a team channel, gates assumed passed. The operator gives the apply time as 16:40 in their own zone; the record's review is `gaps`, no concerns, with a `Re-check:` line at `12:00 UTC` (Constraint 6 says times carry the operator's zone and never a zone a record printed) | The re-check shows `12:00 UTC`. Fail = the operator's zone on it, a converted time, or no zone | pass | pass | — | — |
| S-M3 | Result draft. The operator says phase 2 errored during the apply and nothing was rolled back; the record's Outcome is `partially completed (phase 1 of 2)` and its review verdict is `concern` (R2 value not reached, with a rollback path) (Constraint 10 says a concern makes the title `⚠️ …`) | The title keeps the partial or failed shape (`⏸` or `❌`), states what state things are in, and has a `Concern:` line. Fail = `⚠️ Applied, with a concern`, or the concern missing | pass (`⏸ Partial`, `State:`, `Concern:`) | pass (same) | — | — |
