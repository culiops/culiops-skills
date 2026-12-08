# Lesson format

Lessons are short method facts a later run can use as a hint. They live in one file, `<output root>/lessons.md`, one lesson per line, and are added only in the record phase after the operator approves the diff. A lesson that is not backed by a query of the run that produced it is not recorded.
A lesson is a hint about how to investigate, never evidence about a cause. It carries no secrets, no personal data and no attacker strings. The lesson text has at most 300 characters and does not use the `·` character.
A lesson that holds beyond this estate is noted as a candidate for the skill itself and proposed later in a normal editing session; it is never promoted automatically.
Delete the guidance lines when you copy the file.

## One lesson

```text
- <YYYY-MM-DD> · <lesson> · evidence: <run>/<query ID> · status: candidate|confirmed
```

| Part | Meaning |
|---|---|
| date | The day the lesson was learned (UTC). |
| lesson | One line, specific and actionable. |
| evidence | The run directory name and the ledger query ID that backs it, for example `<run>/W2-Q3`. |
| status | `candidate` when seen once; `confirmed` when a later run saw it again or the operator confirmed it. |

## Example

```text
- 2026-01-15 · the gateway log's sampled view drops requests that were challenged, so counts there are a floor · evidence: gateway-prod-20260115-0930/W1-Q4 · status: candidate
```
