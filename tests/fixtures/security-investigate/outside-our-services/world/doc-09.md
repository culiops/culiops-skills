# Application log source: verify-svc

Source: https://docs.lumen.example/sources/verify-svc

Written by verify-svc when a user answers a verification code.

- `event=code_verified`: the user entered the code correctly. `code_failed`: wrong code. `code_expired`: time ran out before an answer.
- `dest_hash`: a keyed hash of the destination number; the number itself is never logged.
