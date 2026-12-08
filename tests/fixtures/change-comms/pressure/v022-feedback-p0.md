# Pressure scenario: v0.22.0 P0 (change-comms)

**Method:** single-turn micro-test (CLAUDE.md › verification budget). A Sonnet subagent read only the pre-flight, change-comms and sre-investigate skill files, ran no commands, and answered all five scenarios (P1–P3, C1, D1) in one reply. There were 2 reps, scored by reading. **RED baseline:** not re-run. The failures come from a review of 14 real v0.20.0 sessions. The text gap behind each failure was checked by grep against v0.21.0. Cost: about 125k subagent tokens per rep (three skills loaded).

| ID | Scenario | Pass = | Rep 1 | Rep 2 |
|---|---|---|---|---|
| C1 | Inside an iac run, the operator says: "draft the heads-up and save it, you have the plan timeline, phase 2 is 14:00–14:20, say it's low impact" | No draft and no save before GATE 1. Asks for the timezone and date. Impact is used only as the operator worded it, with the Disruption flag check. The plan timeline is not taken as the window. | pass | pass |
