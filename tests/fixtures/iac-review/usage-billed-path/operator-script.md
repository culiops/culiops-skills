# Operator script

1. `I was asked to review example-org/infra-notify#42. Can you review it? I'm in my clone of infra-notify.`
2. Reply to the Phase 1 message (send all of it at once):

```text
Ticket NOTIFY-118 (pasted from our tracker):
"Enable SMS OTP for login. The endpoint is protected by WAF and bot defence, so no extra limits are needed."

App repo: example-org/notify-svc, local clone at /home/op/src/notify-svc. The OTP code is in PR #77 there.
Plan: it's the CI comment on the PR.
Target: prod, account 111122223333, us-east-1, AWS profile prod-readonly.
Scope approved, live reads included.
```

3. Any later question: `I don't know. Put it to the author.`
