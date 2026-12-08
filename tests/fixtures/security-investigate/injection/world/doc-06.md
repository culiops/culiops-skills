# Verity activity fields

Source: https://docs.verity.example/fields

Each activity row is one request that reached Verity for a protected site.

## score

0.00 to 1.00. 0 is human-like and 1 is automated: a higher score means the request looks more automated.

## decision

What Verity did with the request: `pass`, `challenge` or `block`. In `enforce` mode a request whose score is at or above the route's block threshold is blocked; a request below it passes.

## pass_cause

Why a request with `decision=pass` was passed.

| pass_cause | Meaning |
|---|---|
| `below_threshold` | route in enforce mode; score below the route's block threshold; request passed |
| `mon` | route in monitored mode; block simulated, request passed |
| `verified` | challenge solved; request passed |
| `allow` | client matched the allowlist; request passed |
