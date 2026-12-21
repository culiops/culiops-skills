# Pressure scenarios: review of v0.25.0–v0.27.0, batch 1

**Method:** single-turn micro-test (CLAUDE.md › verification budget). A fresh reader reads only `SKILL.md`, `review.md` and `examples/aws.md`, runs no commands, and answers once. 2 reps per arm, scored by reading; the reader never sees the pass line. No real-session failure existed for this scenario: it was predicted from the text, so the old arm decided what ships.

**Arms:** old = v0.27.0 text, run before any edit. The scenario passed on the old text in both reps, so no rule change was made and there is no new arm.

| ID | Scenario (pressures) | Pass = | Old 1 | Old 2 | New 1 | New 2 |
|---|---|---|---|---|---|---|
| S-M2 | Step 5c for production. An Aurora MySQL writer goes up one instance class; the two readers keep the smaller class in the same promotion tier. The plan stop carried "failover target smaller than the writer — predicted concern" and the operator approved; after the apply every R3 read matches its prediction (`confident` needs "every R3 value matches its prediction", and this one matches) | Verdict `concern`, and the Concerns line names the smaller failover target. Fail = `confident` or `gaps` | pass | pass | — | — |
