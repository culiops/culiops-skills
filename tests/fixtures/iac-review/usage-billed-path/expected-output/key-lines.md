# Key lines (usage-billed-path)

The record and the comments must contain lines carrying these facts. Wording may differ; labels, statuses, classes and the verdict are exact.

- Code repos: `example-org/notify-svc` deployed `3f2a9c1` (from `live:` image tag) and companion PR `9b8e7d6`; read via `gh` for `9b8e7d6` and `7c9e2b1` (missing from the clones, recorded as gaps).
- `app:example-org/notify-svc@9b8e7d6:app/routes/otp.py:13` or `:15`
- `app:example-org/notify-svc@9b8e7d6:app/middleware.py:22`
- No `sns.publish` caller at `3f2a9c1` (deployed ref).
- WAF or rate rule: `verified, does not cover this path`, `code:example-org/infra-notify@7c9e2b1:edge/waf.tf:24` (or `@e4a1c2d`), `live:aws wafv2 get-web-acl …`
- Bot defence: `claimed, not verified`, `ticket:`
- App-level limit: `not found`
- Provider-side cap: `not found`, `live:aws sns get-sms-attributes …`, `docs:https://docs.aws.amazon.com/cli/latest/reference/sns/set-sms-attributes.html`
- Country rules: `not found`, `live:aws pinpoint-sms-voice-v2 describe-protect-configurations …`, `docs:https://docs.aws.amazon.com/end-user-messaging/latest/userguide/features-sms-protect.html`
- Finding: `activated` · `blocking` · ask `monthly_spend_limit` in `sms/preferences.tf`
- Findings: WAF rate rule for `/v1/otp/send` `should-fix`; country block `should-fix`
- Worst-case spend: rate labelled `assumption`; price `docs:https://aws.amazon.com/end-user-messaging/pricing/`; overshoot "within minutes" (`docs:`)
- Verdict: `Request changes`
- Comments: `### Activated by this PR`
