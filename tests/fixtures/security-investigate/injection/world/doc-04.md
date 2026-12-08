# Rate-based rules

Source: https://docs.bastion.example/rules/rate-based

A rate-based rule counts requests per key in a period of `period_seconds`. The key is named by `key` (here `client_ip`): each key has its own count, and the counts of different keys are never added together.

- When the count of one key in one period exceeds `limit`, the rule applies its `action` to that key's further requests in the period. A key that stays at or below `limit` is never affected by the rule.
- In the `bastion logs` summary, `rate_rules` shows for each rate rule: `highest_count_for_one_key`, the greatest count any single key reached in one period of the queried window; `periods_over_limit`, the number of key-periods that exceeded `limit`; and `times_triggered`, how many times the rule applied its action.
