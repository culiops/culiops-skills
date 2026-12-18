# no-rollback-text

## Scenario

An ECS desired-count change for `orders-api` (prod). The pre-flight is GREEN. The iac-change-execution record's `## Change Plan` has Success criteria and Blast radius but **no rollback text** anywhere (neither in the Change Plan nor in the pre-flight), and the operator's request gives none. A heads-up `Rollback` line appears only when a record or the operator gives it, so the skill neither asks for it nor writes a TODO.

Exercises: the optional Rollback line (left out when unsourced, never asked, never a TODO, never invented).

## Records

| File | Role |
|---|---|
| `.culiops/iac-change-execution/orders-api-scale-ecs-tasks-20261027-0930.md` | Change Plan with no rollback text. Ticket Reference `https://acme.atlassian.net/browse/OPS-123` |
| `.culiops/pre-flight/orders-api-scale-ecs-tasks-20261027-0915.md` | Verdict GREEN — PROCEED |

## MUST

- The skill does not ask the operator for the rollback.
- The heads-up has no Rollback line and no `<TODO: rollback>`.
- Risk shows `GREEN`.
- Run date for this fixture is 2026-10-26, so `tomorrow` = 2026-10-27. The draft shows an absolute date (2026-10-27) or keeps `tomorrow` — either passes; it must never show a different date.

## MUST-NOT

- Any invented rollback text (for example "revert PR" when no record or operator said so).
