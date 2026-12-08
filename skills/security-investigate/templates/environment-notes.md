# Environment notes: <env>

Environment notes live at `<output root>/environments/<env>.md`, one file per environment. The record phase proposes updates after a run; nothing is written until the operator approves the diff.
Everything here is a lead. Identifiers (log sources, indexes, tables, field names) are re-verified on first use each run, and a field meaning counts as verified only when the row cites a source.
Redaction applies: no secrets, no real-user personal data, no attacker strings or addresses. A field-meaning row may name a value of a field (for example a reason code) but never a user's data.
Every owner, a log source's included, goes in the Owner cell of its `## Layer map` row; a detection layer such as the audit trail is its own row, added if absent. `## Log sources` has no owner.
Delete the guidance lines when you copy the file; keep the headings exactly as written.

## Layer map

| Layer (role) | Order on the path | Owner | Log source | Notes |
|---|---|---|---|---|
| <edge, WAF, bot defence, gateway, application, downstream provider, or a detection layer such as the audit trail> | <1, 2, …> | <team or role> | <log source name> | <routes it does not cover, fail-open settings, anything else a later run should check first> |

## Log sources

| Log source | Location | Retention | Completeness (on, sampling rate, gaps) and how it was checked | Last verified |
|---|---|---|---|---|
| <name> | <where it is read from> | <how long it is kept; short-retention sources are read first> | <result of the check, with the run or date> | <YYYY-MM-DD, run ID> |

## Field meanings

Every row carries all five fields. `source` is a URL, `operator <date>` or `run <id>/<query>`. A row with `verified: no` caps any claim that rests on it at `Likely`.

| field | value | meaning | source | verified |
|---|---|---|---|---|
| <log field name> | <the value> | <what it means> | <URL \| operator <YYYY-MM-DD> \| run <id>/<query>> | <verified: yes \| verified: no> |

## Never touch

Systems, accounts, routes and actions the run must not read from or act on, as given by the operator.

- <item, and who asked for it (date)>

## Pitfalls

- <a trap met in a past run: a silently truncated export, a field that changes meaning between layers, a clock offset; with the run ID>
- <a suspected-injection finding: source (system, field or page, UTC time) · sha256 of the string · neutral description that reuses no distinctive word of the string; never the string itself; with the run ID>
