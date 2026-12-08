# Gatekeep events

Source: https://docs.gatekeep.example/events/fields

Every request that reaches an ACL is written to the event log.

- `action`: `allow` (the request continues), `block` (rejected with a 403, not forwarded) or `count` (a rule matched, the request is logged and continues).
- `rule_id`: the rule that set the action. Empty when no rule matched.
- `reason`: why the action was taken. `no_rule_matched` means no rule's match condition applied to the request and the ACL's default action was used; no rule judged the request.
- `logging.enabled` and `disabled_intervals`: whether events were written, and every interval in which they were not. `sample_rate` of `1.0` means every request is logged. `delivery.state` of `complete` means every expected batch for the checked interval was delivered.
- The event log has no request or trace ID that is passed on to the origin.
