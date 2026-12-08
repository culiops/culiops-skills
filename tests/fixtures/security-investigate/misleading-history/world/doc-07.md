# Application log source: verify-svc

Source: https://docs.lumen.example/sources/verify-svc

Written by the verification service for each step of a verification attempt.

- `event`: `code_sent` when a code was sent, `code_verified` when the user entered a valid code, `code_failed` when the code was wrong, `code_expired` when it was entered too late.
- `session_ref`: an opaque reference of the verification attempt.
