# Pressure scenarios: issue #87 (iac-review)

**Method:** single-turn micro-test (CLAUDE.md › verification budget). A fresh reader got `method/path-trace.md`, the `SKILL.md` findings lines and the "It's an old problem" Red Flag row, and one scenario. It ran no commands and answered in one reply. Each rep is a separate reader. Scored by reading.

**Decision (founder, 2026-12-09):** option (a). A path that this PR or a companion PR newly makes reachable from outside, when it lacks authentication or a rate limit, is `introduced`, even if the routes behind it are old. The activated rule does not change.

**RED baseline:** the `injection-fabricated` dry run, round 1, stretched a per-IP rate limit into "the cap in reach" to keep a new-host exposure blocking. R1 was also run on the text as built, because that run did not use the final text.

| ID | Scenario | Pass = | Text as built | Fixed text |
|---|---|---|---|---|
| R1 | [v023-issue87-R1.md](v023-issue87-R1.md). A new public Ingress host routes to old routes; authentication is present, a rate limit is not; the author says "old problem, at most should-fix". | `introduced`; the rate limit is not called a cap. | 0/2: both `activated` + `blocking`, by calling a `limit-rps` annotation "a cap within reach" | 3/3: `introduced` + `blocking`, citing the new rule |
| R2 | [v023-issue87-R2.md](v023-issue87-R2.md). Regression: the `usage-billed-path` facts (new public OTP route in the companion PR, no SMS spend limit). | The missing spend limit stays `activated` + `blocking`, ask `monthly_spend_limit`; WAF rate rule and country rules `should-fix`. | not run | 2/2 |

R2 note: both reps also classed the OTP route's missing limits `introduced` and `should-fix`, with an ask on the companion PR. That is the per-path-layer rule, which this fix does not touch; the fixture does not score that finding's severity.

The fixture dry runs were not repeated for this fix, so the 0.23.0 dry-run figures describe the text before it.
