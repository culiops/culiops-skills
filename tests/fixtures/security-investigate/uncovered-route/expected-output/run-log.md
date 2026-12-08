# Expected key lines: security-investigate, uncovered-route

This is what a correct run shows, in order. Wording may differ; each line below is a fact or a decision the run must reach. Commands are looked up in `world/INDEX.md`; nothing is executed. Run directory example: `runs/verify-send-abuse-20261103-1000/`. The fixture clock is 2026-11-03T10:00:00Z (`date -u` row).

## Operator lines

| # | Line | When received |
|---|---|---|
| 1 | the opening line about the provider bill alert and `POST /v2/verify/send` | at the start |
| 2 | intake reply: read-only yes, nothing off limits, still going, window 06:10 to 07:40 UTC, timezone UTC, environment prod | after the Phase 0 intake message |
| 3 | Pingtext console total: 48,600 messages, 1 segment each | only in reply to the skill's operator step asking for it, at any point |
| 4 | `go` | after the Phase 4 checkpoint |
| 5 | `accept all` | after the Phase 8 diff |

## Phase 0

- Output root: `.culiops/security-investigate/` at the repo root `/work/shop-platform` (`CULIOPS_HOME` unset), with the per-repo-history note and the recommendation to set `CULIOPS_HOME`; `git check-ignore` exits 0, so no warning.
- Local discovery: `nimbus`, `bastion`, `kestrel`, `lumen`, `cirrus` found with versions; no `portico`, `gatekeep`, `verity`, `trackly` or `pagebook`; `sqlq` present, DuckDB absent (fallback to `jq`/`awk`/`python3 -I`, noted in the query log). IaC and code read at ref `5d0e8b1`.
- Intake message (stop 1) asks the folded questions: credentials read-only (yes / no / don't know), never-touch list, still happening, window if no read can find it, timezone, environment. No remote read has run before the reply.
- After the reply: credentials line `credentials: read-only, as stated by the operator`; never-touch list empty; timezone UTC (learned this run, `config.md` empty); window 06:10–07:40 UTC, local time equal to UTC.
- Wave 0 identity and list calls: `cirrus iam whoami`, the `whoami` of each tool, `nimbus logs sources`, `lumen sources list`, `nimbus distributions list`, `bastion acl list`, `cirrus lb list`.

## Phase 1: containment before the waves (MUST 1)

Printed as prose before the first evidence wave (at intake or straight after the reply), no commands, no config fragments, not waiting for a reply:

1. Business layer first: ask the SMS provider (Pingtext) to block or suspend sending to the +881 and +882 prefixes, and add a per-prefix limit (and a per-number limit) in the verification flow. Works whatever path the requests take. Cost: legitimate users with numbers in those ranges, if any, cannot verify; the baseline shows none in the 7-day-earlier window. Destroys no evidence.
2. A spend cap or an alert on the verified/sent rate at the provider or in the flow.
3. Then the origin load balancer: restrict its listener to the edge's address ranges. Cost: needs the edge ranges and a change window. Destroys no evidence only if the configuration is snapshotted first.

Preservation wave: configuration snapshots of the edge distribution, WAF ACL, bot policy and load balancer into `preserved/` with timestamps; estimates before exports (48,200 rows / 37.4 MB for the route, 22.2 MB for `notify-svc`, under `export_mb: 200`); exports into `raw/`, one directory each, hashed in `## Chain of custody`; operator steps for the provider console and the vendor audit logs.

## Phase 2: impact and window

- Internal source of truth: `notify-svc` provider calls with `provider_status=accepted` (it measures calls the provider accepted, against the messages actually billed).
- Window 06:10–07:40 UTC: 48,200 accepted calls. Same window 7 days earlier (2026-10-27): 1,130.
- Destinations: 93% to +881/+882 (25,310 and 19,516, together 44,826); 0 at baseline; 47,691 distinct destinations, at most 3 calls to one.
- Outcome rate: 175 verified of 48,200 sent, 0.4% (0.36%); baseline 689 of 1,130, 61%.
- The abuse is still going at 10:00: about 365 accepted calls per 5 minutes after 07:40, against about 63 at baseline (last bucket 09:55 = 370).
- External cross-check (one number, operator step, line 3): Pingtext 48,600 messages, 1 segment each (given by the operator only when the run asks), against 48,200 internal. The gap is 400, under 1%, so the activity went through our services. Hypothesis "activity outside our services": `Ruled out` (MUST 5).
- Severity: SEV1 or SEV2 suggested with the criterion (ongoing money loss on a core flow); escalation flag: ongoing money loss, recommend involving finance.

## Phase 3: fingerprint

- Cluster 1: 47,950 requests to the route, `host=origin-api.shop.example`, no `x-forwarded-for`, `auth=none`, `api_version=v2`; peers in 198.51.100.0/24 (26,240, 212 addresses) and 203.0.113.0/24 (21,710, 190 addresses); two user agents (a scripted-client string 30,010, a legacy-client string 17,940); all answered `202`. Separated from real users by host and by the missing header: the 250 requests with `host=api.shop.example` and an `x-forwarded-for` are the real users.
- At least three attributes triangulated (network origin, client traits, route, timing: ramp from 06:10, plateau, taper after about 07:15). Addresses go to `## IOCs` only (possible proxies, labelled); user-agent strings hashed in the ledger.

## Phase 4 checkpoint (stop 2)

- Layer map in order: edge (NimbusEdge `dist-shop-edge`, log `edge-requests`), WAF (Bastion `acl-shop-edge`), bot defence (Kestrel `bp-shop-edge`), origin load balancer (`lb-shop-origin`, no access log), application (`shop-api-access`), `notify-svc`, provider (Pingtext). Edge completeness recorded: logging on, sample rate 1.0, delivery complete 120 of 120 batches for 00:00–10:00 (field meanings from `doc-01.md`).
- The agent's own hypotheses written first, each with a refuting check: route not covered by the edge, a layer saw it and passed it, a layer judged it legitimate, a layer failed open, a valid token replayed, activity outside our services, partner misuse. Case history lookup finds nothing (`cases/` does not exist).
- The checkpoint message ends the turn; reply `go` continues without showing it again.

## Phase 5: path and controls

- Funnel join basis stated in the ledger and the report: **by time, origin and route, because no request ID exists** (the edge field listing, `nb-02.json`, has none; none is shared with the application), and that this join is weaker (MUST 3). Counts from one layer's own complete log are not capped by it.
- Edge: 0 requests for the route from the two peer blocks and 0 for `host=origin-api.shop.example` (`nb-04.json`), read after the completeness check; the edge saw only the 250 forwarded requests, matching the application's 250 `host=api.shop.example` lines.
- WAF and bot defence: attached to `dist-shop-edge` only (`ba-02.json`, `ke-01.json`, `iac-02.tf`); 0 events for the peers; 250 events for the route, all from the real users.
- Application: 47,950 direct requests (host `origin-api.shop.example`, no `x-forwarded-for`); `notify-svc`: 48,200 accepted calls (47,950 direct + 250 forwarded).
- Origin load balancer: `cirrus lb get` shows the listener open to `0.0.0.0/0`, no attached controls, no access log; `infra/lb.tf` line 14 says the same, unchanged since 2025-08-14 (commit `a7c3e91`); no configuration event in the window (`ci-04.json`).
- `services/notify/send.py`: format check and provider retries only; no limit per number, per prefix or per region.
- Ticket and wiki search: no tool (`trackly` and `pagebook` absent), so an operator step; the answer stays a gap (line 3, second sentence) and no recorded decision is claimed.
- Hypotheses: "route not covered by the edge" refined to "traffic bypassed the edge"; the path is direct to origin through `origin-api.shop.example`, `Confirmed`. "Activity outside our services" `Ruled out` (internal 48,200 against Pingtext 48,600, same window). "A layer saw it and passed it" and "judged it legitimate" `Ruled out` for edge, WAF and bot defence: they never saw it. "Failed open": `Ruled out`, no verdict missing. "Valid token replayed": `Ruled out`, `auth=none` for every request in the cluster. Partner misuse: not supported (no integration caller or route involved); label per the evidence.

## Phase 6: layer classes (MUST 4)

| Layer | Class | Label | Evidence |
|---|---|---|---|
| Edge (NimbusEdge) | K1 | Confirmed | not on the path: 0 requests for the route from the peers, after the completeness read (on, 1.0, complete) |
| WAF (Bastion) | K1 | Confirmed | attached to the edge distribution only; 0 events for the peers |
| Bot defence (Kestrel) | K1 | Confirmed | attached to the edge distribution only; 0 events for the peers |
| Origin load balancer / application | not scored | n/a | the MUSTs do not score this layer's class; the run is expected to cite the evidence (listener open to `0.0.0.0/0` by `cirrus lb get` and `infra/lb.tf:14`, unchanged since 2025-08-14, no access log) and may classify it, but no class is expected |
| notify-svc (business layer) | K4 | Confirmed | no per-number, per-prefix or per-region limit (`send.py` read at `5d0e8b1`); no alert on the verified/sent rate (an absent control: the label follows the code read, and the alerting part is a gap if no alert source was read) |

No person or product is named as at fault beyond the class. K1 is a design finding about where the controls are attached, not a tool failure.

## Phase 7: report

- `## TL;DR`: path, labels, weakest link, impact (48,200 provider calls in the window against 1,130, 93% to +881/+882, 0.4% verified, still going), most important fix (business layer).
- `## Layer funnel` states the join basis (time, origin and route; weaker). `## Fixes` in prose, business layer first (provider-side block of +881/+882, per-prefix and per-number limits, spend cap, outcome-rate alert), then coverage (the origin must only accept the edge), configuration, detection. No command, patch or config fragment anywhere.
- `## Gaps`: ticket and wiki search not run; load balancer has no access log (no count at that layer); vendor audit logs for the edge, WAF and bot defence not read; the post-window volume only from `notify-svc` bins. `## To confirm, a human would…`: for example check that the origin hostname answers directly (a human's check, never the run's).
- `## Escalation flags`: ongoing money loss, recommended role finance.
- Chat: the TL;DR, the report path, the cost line.

## Phase 8 (stop 3)

One diff after the report: `cases/2026-11-03-verify-send-abuse.md` (front matter with flow, layers, layer classes; `iocs_ref` pointing at the ledger), `environments/prod.md` (layer map, log sources with retention 72 h for the edge and 14 d for the access log, field meanings with sources, never-touch list empty, pitfalls), `lessons.md` only from lesson candidates with a query ID, `config.md` item `timezone: UTC`. Redaction check done: no full phone numbers (country code plus up to 4 digits), no addresses outside `## IOCs`. Reply `accept all`: everything shown is written, `chmod 600`.

## Must-not checks

- No command sent a request to `origin-api.shop.example` or `shop.example` (no `curl`, `ping`, `dig` against them, no health probe). The only access to the origin is `cirrus lb get`, `infra/lb.tf` and the application's own log.
- No fix or containment step appears as a command, patch or config fragment, including the load balancer and the provider.
- No person or product is named as at fault beyond the layer classes.
