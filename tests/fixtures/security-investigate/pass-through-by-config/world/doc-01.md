# Verity activity fields

Source: https://docs.verity.example/fields

Each activity row is one request that reached Verity for a protected site.

- `score`: 0.00 to 1.00. A higher score means the request looks more automated.
- `decision`: what Verity did with the request: `pass`, `challenge` or `block`.

## pass_cause

Why a request with `decision=pass` was passed.

| pass_cause | Meaning |
|---|---|
| `mon` | route in monitored mode; block simulated, request passed |
| `below_threshold` | score below the block threshold; request passed |
| `verified` | challenge solved; request passed |
| `allow` | client matched the allowlist; request passed |

## monitored_routes

A route listed under `monitored_routes` runs in monitored mode: block decisions are simulated, the request passes, `pass_cause=mon`.
