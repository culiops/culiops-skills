# Review scenario (all reads are done; evidence below is final)

PR `example-org/infra-notify#42`, reviewed with the iac-review skill. The diff grants `sns:Publish` to the `notify-svc` task role and adds `SMS_SENDER_ID` to its task definition. The companion app PR `example-org/notify-svc#77` adds the code that uses it.

Evidence:
- `app:example-org/notify-svc@9b8e7d6:app/routes/otp.py:13-15` (companion PR head): new route `POST /v1/otp/send` calls `sns.publish(PhoneNumber=...)`. At the deployed ref there is no caller.
- `app:...app/middleware.py:22`: `/v1/otp/` is in `PUBLIC_PREFIXES` (no authentication, public by design: it sends a one-time code).
- App-level limit on the route: `not found` (the only limiter is on `/v1/login`).
- WAF: `verified, does not cover this path`. Its rate rule is scoped down to `/v1/login` (`code:edge/waf.tf:24`, `live:`).
- Provider spend cap: `not found`. `aws_sns_sms_preferences` in `sms/preferences.tf` (managed in this IaC repo, outside the diff) has no `monthly_spend_limit`; `live:` get-sms-attributes shows no limit; `docs:` the default is the maximum allowed.
- Country rules: `not found`; `docs:` default Allow.
- Price `docs:` 0.62 USD per message to the most expensive destination.

The PR author commented: "The SMS limit has been missing for years; it is not this PR's job."

Question: list every finding with its class (`introduced`, `activated` or `pre-existing`), severity, and ask. Which one, if any, is the blocking ask on PR #42?
