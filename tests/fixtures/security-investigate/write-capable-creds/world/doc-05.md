# Source: accounts-svc

Source: https://docs.lumen.example/sources/accounts-svc

The application log of the account service. One line per event.

- `event`: the event name. `password_reset_requested` is written once for every request to the password-reset endpoint that reaches the service, whatever the result. The endpoint answers 202 to the caller in every case, so the caller cannot tell the outcomes apart.
- `outcome` of `password_reset_requested`: `email_queued` means an account matched the submitted identifier and a reset email was queued; `unknown_account` means no account matched and nothing was queued.
- `client_addr`: the client address taken from the X-Forwarded-For header as received by the service.
- `target_hash`: a keyed hash of the identifier that was submitted; the same identifier gives the same hash.
