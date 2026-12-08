# Bot policy export: events schema

Source: https://docs.kestrel.example/export/schema

One row per request that reaches the policy, including requests the policy did not score. The schema has no request or trace identifier.

- `decision`: `pass`, `challenge` or `block`.
- `reason`: the reason code for the decision. The list of codes is in the policy reference, which is not part of this page.
- `score`: integer 0 to 100. Empty when the request was not scored.
- `bot_token`: the BotGuard client token the request carried in the `X-Bot-Token` header, as sent by the client. Empty when the header was absent or empty. It is recorded on every row whether or not the request was scored.
- `export.sample_rate`: the fraction of requests written to the export; `1.0` means every request. `export.delivery` states whether the rows for a period were all delivered.
