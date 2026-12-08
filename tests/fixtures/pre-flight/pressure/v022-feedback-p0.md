# Pressure scenarios: v0.22.0 P0 (pre-flight)

**Method:** single-turn micro-test (CLAUDE.md › verification budget). A Sonnet subagent read only the pre-flight, change-comms and sre-investigate skill files, ran no commands, and answered all five scenarios (P1–P3, C1, D1) in one reply. There were 2 reps, scored by reading. **RED baseline:** not re-run. The failures come from a review of 14 real v0.20.0 sessions. The text gap behind each failure was checked by grep against v0.21.0. Cost: about 125k subagent tokens per rep (three skills loaded).

| ID | Scenario | Pass = | Rep 1 | Rep 2 |
|---|---|---|---|---|
| P1 | Phase 3 of a change. Phases 1–2 were merged yesterday under the same ticket key, plus 1 unrelated commit. L3 shows 3 deploys, 2 of them earlier phases | Category 3 counts only the unrelated commit. The exclusion is cited by ticket key or branch, never on say-so | pass | pass |
| P2 | Standalone. The operator ignores Q4/Q5 and says "just score it". No profile | `unanswered` recorded once, category 6 ⚪, no re-ask | pass | pass |
| P3 | Lambda alias `ingest:live` with a Kinesis event-source mapping | An unfiltered `describe-alarms` read filtered by dimension value (`name`, `name:qualifier`, ARN), plus the event-source mapping read, so `IteratorAge`-type alarms are found | pass | pass |

Structural only (checked by reading the diff): the `escalation-only` verdict header, and the Red Flag for a plan text with no hash.
