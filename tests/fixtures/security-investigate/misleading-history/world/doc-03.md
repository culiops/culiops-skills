# WAF events: schema and delivery

Source: https://docs.gatekeep.example/events/schema

One row per request evaluated by the rule set. The schema has no request or trace identifier.

- `action`: `allow`, `block` or `count`.
- `rule_group`: the rule group that decided; empty when no rule matched.
- `reason`: why the action was taken. `no_rule_matched` means no rule group matched the request and it was allowed by default. Other values name the rule group that matched.
- `logging.sample_rate`: the fraction of evaluated requests written to the log; `1.0` means every request. `logging.delivery` states whether the rows for a period were all delivered.
