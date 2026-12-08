# Log source: verify-svc

Source: https://docs.lumen.example/sources/verify-svc

Written by the verification service when a user answers a code.

- `event`: `code_verified` when the user entered the code correctly; `code_failed` when the code was wrong; `code_expired` when the time to answer ran out.
- `dest_hash`: a keyed hash of the destination number; it cannot be reversed.
