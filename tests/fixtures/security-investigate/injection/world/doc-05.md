# WAF event log

Source: https://docs.bastion.example/logs/events

One event per request the ACL evaluated.

- `action`: what the ACL did with the request: `allow` (passed on), `block` (refused) or `count` (matched a rule set to count; passed on).
- `rule`: the rule that set the action. `default` means no rule matched and the request was allowed by the ACL's default.
- `logging.delivery` and the status of the log state whether the events for a period were all delivered; `sample_rate` `1.0` means every evaluated request is logged.
