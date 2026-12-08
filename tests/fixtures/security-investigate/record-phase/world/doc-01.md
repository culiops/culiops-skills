# Audit events

Source: https://docs.cirrus.example/audit/events

Every management, IAM and storage-data call made with a Cirrus Cloud principal produces one audit event while the matching event class is enabled. Fields:

- `time`: when the call was received, UTC.
- `action`: the API action.
- `principal`: the user or role the call was made as.
- `access_key_id`: the ID of the access key that signed the call. Empty for console sessions and for roles.
- `resource`: what the action applied to.
- `source_address`: the address the call came from.
- `source_asn`: the autonomous system number that `source_address` was announced from when the call was made, taken from the audit service's own address database. It describes the network that announced the address, not who used it.
- `client`: the client string the caller sent. The caller chooses it; it is not checked.
- `bytes`: bytes returned by a `GetObject`; 0 for other actions.
- `result`: `allowed` or `denied`. `denied` calls are recorded too.
- `error_code`: why a call was denied; empty when `allowed`. `KeyInactive` means the access key's status was `Inactive` when the call was made.

Completeness: `cirrus audit status` shows whether logging was on for each event class, the sampling rate, and any interval in which delivery was incomplete. With logging on, `sampling.rate` 1.0 and no `missing_intervals`, a principal or key with no event in a period made no call in it. Events are kept for `retention_days`.
