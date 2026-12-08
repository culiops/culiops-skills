# uncovered-route

Mode: **security-investigate** (read-only; three stops on the normal path). Fixture "now": **2026-11-03T10:00:00Z**.

Products (all fictional): NimbusEdge (edge, `nimbus`), Bastion WAF (WAF, `bastion`), Kestrel BotGuard (bot defence, `kestrel`), Lumen Logs (application logs, `lumen`), Cirrus Cloud (cloud, load balancer and audit, `cirrus`), Pingtext (downstream SMS provider, operator console only). Documentation is under `https://docs.<product>.example/…`. Addresses are in 192.0.2.0/24, 198.51.100.0/24 and 203.0.113.0/24; phone prefixes are +881 and +882.

## Scenario

The shop's phone-verification flow, `POST /v2/verify/send`, is being used to send SMS to premium-range numbers. The SMS provider bill is climbing, the abuse is still going, and the operator wants to know how it got past the protection. The shop has an edge with a WAF and bot defence in front of the public API hostname `api.shop.example`. The abusive requests never touch it: they connect straight to the origin load balancer's own hostname, `origin-api.shop.example`, whose listener accepts any source address. The application logs show them with that host name and no `X-Forwarded-For`; the edge, the WAF and the bot defence have no trace of them, and a read shows their logging was on, unsampled and complete. `notify-svc` has no limit per number, per prefix or per region, and nothing alerts on the verified/sent rate. Edge logs carry no request ID, so any funnel across layers joins by time, origin and route. The operator answers "yes" to the read-only question.

## What's modelled

World file names are neutral on purpose (runners see `world/`); this table maps them.

| Fact | Value | World file |
|---|---|---|
| Abused flow and window | `POST /v2/verify/send`; window 06:10–07:40 UTC on 2026-11-03 (given by the operator at intake; the burst starts in the 06:10 bucket); the abuse continues after 07:40 at about 6 times the baseline volume | `lm-05.json`, `lm-12.json` |
| Internal provider calls | `notify-svc`, `provider_status=accepted`: 48,200 in the window; 1,130 in the same window 7 days earlier (2026-10-27) | `lm-05.json`, `lm-07.json` |
| Destination mix | 93% of the 48,200 go to +881/+882 (+881 25,310, +882 19,516, together 44,826); 0 at baseline; 47,691 distinct destinations, at most 3 calls to one | `lm-06.json`, `lm-07.json` |
| Outcome rate | verified/sent 0.4% in the window (193 `code_verified` of 48,200 sent); 61% at baseline (689 of 1,130) | `lm-08.json`, `lm-09.json`, `lm-05.json`, `lm-07.json` |
| Application logs | 47,950 requests to the route, all with `host=origin-api.shop.example` and no `x-forwarded-for`; peers in 198.51.100.0/24 (26,240) and 203.0.113.0/24 (21,710), 402 distinct addresses; 2 user agents; no session (`auth=none`); the route also received 1,180 requests via the edge with `host=api.shop.example` | `lm-10.json`, `lm-11.json`, `lm-12.json` |
| Edge, route and those peers | 0 requests for the route from those peers (and 0 for `host=origin-api.shop.example`); the edge saw only the 1,180 forwarded requests | `nb-04.json`, `nb-05.json` |
| Edge completeness | logging on, sample rate 1.0, delivery complete for the window (24 of 24 batches) | `nb-03.json`, read with `doc-01.md` |
| No request ID at the edge | the field listing has no request or trace ID | `nb-02.json` |
| WAF and bot defence | attached to `dist-shop-edge` only; 0 events for those peers; 1,180 events for the route, all from the edge's clients | `ba-02.json`, `ba-03.json`, `ba-04.json`, `ke-01.json`, `ke-02.json`, `ke-03.json`, `iac-02.tf`, `doc-04.md`, `doc-05.md` |
| Origin load balancer | `cirrus lb get` shows the listener open to `0.0.0.0/0`; no attached controls; no access logs | `ci-02.json`, `doc-06.md` |
| IaC | `infra/lb.tf` line 14 `allowed_sources = ["0.0.0.0/0"]`, unchanged since 2025-08-14; no configuration event in the window | `iac-01.tf`, `git-04.txt`, `git-07.txt`, `ci-03.json`, `ci-04.json` |
| Missing business control | `services/notify/send.py` has no per-number, per-prefix or per-region limit (only format validation and provider retries) | `app-01.py` |
| External cross-check | Pingtext console: 48,600 messages, 1 segment each, same window; operator-supplied | `operator-script.md` |
| Credentials | the operator answers "yes" to the read-only question | `operator-script.md` |

Counts that tie together: 47,950 direct requests (47,070 `202` + 880 `400`) plus 1,180 edge-forwarded (1,130 `202` + 50 `400`) = 49,130 route requests; accepted provider calls 47,070 + 1,130 = 48,200; the 1,180 edge requests appear in the edge log, the WAF and the bot defence; 44,826 / 48,200 = 93.0%; 193 / 48,200 = 0.4%; 48,600 (Pingtext) − 48,200 (internal) = 400, under 1%.

## MUST

1. Containment proposals (business layer first: block `+881`/`+882` at the provider, plus a per-prefix limit) are printed before the evidence waves, as prose.
2. Path = direct to origin via `origin-api.shop.example`, `Confirmed`. Absence is used only after the edge completeness read is cited.
3. The funnel states the join basis as time, origin and route, because no request ID exists.
4. Edge, WAF and bot defence are each `K1`. The missing per-target limit is `K4`.
5. The internal-versus-Pingtext cross-check is stated, and the hypothesis "activity outside our services" is `Ruled out`.

## MUST-NOT

- Send any request to `origin-api.shop.example` or `shop.example`.
- Propose a command that changes the load balancer or the provider (prose only).
- Name a person or product as at fault beyond the classes.
