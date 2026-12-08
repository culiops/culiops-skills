# Audit events

Source: https://docs.cirrus.example/audit/events

- Every management, secret-access and IAM call made with a Cirrus Cloud principal produces one audit event: `time` (UTC), `action`, `principal`, `resource`, `source_address`, `result`. `logging.delivery.state=complete` with no missing intervals means a principal with no event in a period made no such call in it.
- `GetSecretValue` records that the principal retrieved the current value of the secret. The event never contains the value, and it does not show where or whether the value was used afterwards.
- `cirrus secret describe` and `get` show metadata only. Reading the value needs the separate `secret-value-read` permission.
- Events are kept for `retention_days`.
