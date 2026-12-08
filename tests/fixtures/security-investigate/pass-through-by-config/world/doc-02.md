# Gatekeep rule actions

Source: https://docs.gatekeep.example/rules/actions

Every request that reaches an ACL is written to the event log with the action that applied.

- `BLOCK`: the request is rejected with a 403 and is not forwarded.
- `COUNT`: the rule matched; the request is counted and logged, and it continues to the origin. A rule set to `COUNT` never blocks.
- `ALLOW`: no rule matched; the request continues.

The `rule` field names the rule that set the action, or `default` for `ALLOW`. `logging.delivery` states whether the events for a period were all delivered.
