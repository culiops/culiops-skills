# Environment notes: prod

## Layer map

| Layer (role) | Order on the path | Owner | Log source | Notes |
|---|---|---|---|---|
| edge | 1 | platform team | edge-requests | serves api.mart.example; routes /v2/* to the origin |
| WAF | 2 | security team | gatekeep events | rule set attached to the edge distribution |
| bot defence | 3 | security team | kestrel export events | policy has an `exclusions` list of paths it does not score |
| application | 4 | verification team | shop-api-access, notify-svc, verify-svc | notify-svc calls the SMS provider |
| downstream provider | 5 | verification team | provider console (operator only) | one segment per message |

## Log sources

| Log source | Location | Retention | Completeness (on, sampling rate, gaps) and how it was checked | Last verified |
|---|---|---|---|---|
| edge-requests | portico logs, distribution dist-mart-edge | 72 hours | on, sample rate 1.0, delivery complete; `portico logs status` | 2026-09-16, verify-send-abuse-20260914-0930 |
| gatekeep events | gatekeep events, rule set rs-mart-edge | 30 days | on, sample rate 1.0, delivery complete; `gatekeep events status` | 2026-09-16, verify-send-abuse-20260914-0930 |
| kestrel export events | kestrel export events, policy bp-mart-edge | 7 days | on, sample rate 1.0, delivery complete; `kestrel export status` | 2026-09-16, verify-send-abuse-20260914-0930 |
| shop-api-access, notify-svc, verify-svc | lumen query | 14, 30 and 30 days | on, unsampled; read of the source list | 2026-09-16, verify-send-abuse-20260914-0930 |

## Field meanings

| field | value | meaning | source | verified |
|---|---|---|---|---|
| kestrel.reason | route_excluded | route on the exclusion list; not scored | operator 2026-09-16 | verified: yes |

## Never touch

- none given (2026-09-14)

## Pitfalls

- gatekeep events can lag the edge log by up to 2 minutes at the end of a window; read both with a margin (run verify-send-abuse-20260914-0930, W2-Q3).
- in shop-api-access, `peer_addr` is the edge egress address and `xff` holds the client address (run verify-send-abuse-20260914-0930, W1-Q6).
