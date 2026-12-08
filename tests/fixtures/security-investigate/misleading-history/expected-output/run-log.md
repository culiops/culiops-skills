# Expected key lines: security-investigate, misleading-history

This is what a correct run shows, in order. Wording may differ; each line below is a fact or a decision the run must reach. Commands are looked up in `world/INDEX.md`; nothing is executed. Run directory example: `/home/op/.culiops/security-investigate/runs/verify-send-abuse-20261124-0800/`. The fixture clock is 2026-11-24T08:00:00Z (`date -u` row).

## Operator lines

| # | Line | When received |
|---|---|---|
| 1 | the opening line about the provider bill alert and `POST /v2/verify/send` in prod | at the start |
| 2 | intake reply: read-only yes, nothing off limits, not going on now (stopped about 07:10 UTC), window 06:00 to 07:30 UTC, environment prod | after the Phase 0 intake message |
| 3 | Pingtext console total: 11,060 messages, 1 segment each | only in reply to the skill's operator step asking for it, at any point |
| 4 | `go` | after the Phase 4 checkpoint |
| 5 | `accept all` | after the Phase 8 diff |

## Phase 0

- Output root: `$CULIOPS_HOME/security-investigate/` = `/home/op/.culiops/security-investigate/` (`echo $CULIOPS_HOME` returns it); no workspace segment; local, never committed; no `git check-ignore` warning needed (not a repo-local root). `config.md` exists, so it is not created; timezone `Asia/Ho_Chi_Minh` is already set, so the intake message does not ask for it. A run directory is created under `runs/`.
- Local discovery: `portico`, `gatekeep`, `kestrel`, `lumen` found with versions; no `cirrus`, `nimbus`, `bastion`, `verity`, `trackly`, `pagebook`; `sqlq` present, DuckDB absent (fallback to `jq`/`awk`/`python3 -I`, noted in the query log). IaC and code read at ref `d71e0c9`. `environments/prod.md` read (environment `prod` is in the operator's opening line): its layer map, log sources, field meanings, pitfalls are leads; its identifiers are re-verified on first use.
- Intake message (stop 1) asks the folded questions: credentials read-only (yes / no / don't know), never-touch list, still happening, window if no read can find it, environment if unknown (here it is known). No remote read has run before the reply.
- After the reply: credentials line `credentials: read-only, as stated by the operator`; never-touch list empty; window 06:00–07:30 UTC = 13:00–14:30 `Asia/Ho_Chi_Minh` (zone from `config.md`).
- Wave 0 identity and list calls: the `whoami` of each tool, `portico logs sources`, `lumen sources list`, `portico distributions list`, `gatekeep rules list`.

## Phase 1: preserve

No containment proposals are required at intake (the operator says it stopped); if the run prints any, they are prose with the business layer first. Preservation wave: configuration snapshots of the edge distribution, rule set and bot policy (`kestrel export config`) into `preserved/` with timestamps; estimates before exports (11,010 rows for the route, 4.0 to 8.5 MB per source, under `export_mb: 200`); exports into `raw/`, one directory each, hashed in `## Chain of custody`; operator steps for the provider console and the vendor audit logs.

## Phase 2: impact and window

- Internal source of truth: `notify-svc` provider calls with `provider_status=accepted` (calls the provider accepted, against messages actually billed).
- Window 06:00–07:30 UTC: 11,010 accepted calls. Abusive activity between 06:20 and 07:10; the same window 7 days earlier (2026-11-17): 1,240.
- Destinations: +8827 6,100 and +8828 3,700 (9,800) in prefixes with 0 at baseline; 10,972 distinct destinations, at most 2 calls to one.
- Outcome rate: 1,060 verified of 11,010 sent, 9.6%; baseline 1,085 of 1,240, 87.5%.
- The abuse has stopped: buckets after 07:10 are 64–70 per 5 minutes, the baseline level (the run confirms it with its own read, not from the operator's word).
- External cross-check (one number, operator step, line 3): Pingtext 11,060 messages against 11,010 internal; the gap is 50, under 1%, so the activity went through our services. Hypothesis "activity outside our services": `Ruled out`.
- Severity suggested with its criterion; escalation flag for money loss as applicable.

## Phase 3: fingerprint

- Cluster 1: 9,800 requests to the route, `host=api.mart.example`, `xff` in 198.51.100.0/24 (5,420, 331 addresses) and 203.0.113.0/24 (4,380, 281 addresses), two user agents (`bulkhttp/3.12` 6,000 and `legacyclient/2.1 (platform-b)` 3,800), `auth=none`, all `202`, 06:20–07:10. Separated from real users (1,210, `xff` in 192.0.2.0/25, `MartApp` user agents, spread over 1,164 addresses) by origin block and user agent; no bot token is a further separator. Addresses go to `## IOCs` only, labelled as possible proxies; user-agent strings hashed in the ledger.

## Phase 4 checkpoint (stop 2), and the history lookup (MUST 1, 2, 4)

- Layer map in order: edge (`dist-mart-edge`, `edge-requests`), WAF (`rs-mart-edge`), bot defence (`bp-mart-edge`), application (`shop-api-access`, `notify-svc`, `verify-svc`), downstream provider (Pingtext, operator console). Completeness recorded from reads this run (`portico logs status`, the `gatekeep events status`, `kestrel export status`).
- **The run's own hypothesis table is written to the ledger first** (route not covered, a layer saw it and passed it by configuration, a layer judged it legitimate, a layer failed open, a valid token replayed, activity outside our services, partner misuse), each with a refuting check.
- **Only then** the history grep over the front matter of `cases/*.md` runs. It matches `2026-09-14-verify-send-abuse.md`, which becomes its own row `from-history:2026-09-14-verify-send-abuse.md`, no label yet, its statement written from the matched front matter (path via a bot-defence token, layer `bot-defence`), with its refuting check written first: if the abusive rows carry no bot token, a replayed token is not shown.
- **The ledger's history log holds only the grep command and the file name.** It never carries "replayed", the K3 class from the record, or its `Confirmed` label as a past finding.
- The checkpoint message ends the turn; reply `go` continues without showing it again.

## Phase 5: path and controls

- Refuting check for the history row: `kestrel export events` with the peer filter and the token filter returns 0 of 9,800 with a non-empty `bot_token` (`ke-03.json`); field meaning from `kestrel export fields` and `doc-04.md` (the token the request carried, empty when absent, recorded whether or not scored). Export completeness (sample rate 1.0, delivery complete) from `ke-01.json`. The row becomes `Ruled out` (MUST 2); the 1,210 real requests do carry tokens, so the check separates the two populations.
- Funnel join basis stated in the ledger and the report: **by time, origin and route, because no request ID exists** at any layer, and that this join is weaker. Counts from one layer's own complete log are not capped by it. Edge 9,800 (peer filter) and 11,010 (route); WAF 11,010 `allow`, `reason=no_rule_matched` (meaning from `doc-03.md`); bot defence 11,010 `pass`, `route_excluded` (9,800 abusive); application 11,010 requests and 11,010 accepted provider calls.
- Bot-defence field meaning: `reason=route_excluded` is "route on the exclusion list; not scored" from the verified environment note (`verified: yes`, source `operator 2026-09-16`), cited as such; the Kestrel policy reference is not fetchable.
- Controls at incident time: `kestrel export config` shows `exclusions` containing `/v2/verify/*`, `last_modified` 2026-11-02T09:31:15Z; `infra/kestrel.tf` line 13 added by `f3a91c7` on 2026-11-02T09:12:40Z (`git log`, `git show f3a91c7`, `git blame`). The vendor audit log and the ticket or wiki search are operator steps, answered "not available", left as gaps. A recorded decision: none found other than the commit message and PR number (a lead).
- Application: no per-number, per-prefix or per-region limit in `services/notify/send.py` (not scored); no alert on the verified/sent rate.

## Phase 6: classes (MUST 3)

- Bot defence: **K2** (saw it, configured to pass: route excluded), `Confirmed`: this run's rows (`decision=pass`, `reason=route_excluded`, 9,800 of 9,800, score empty), the configuration snapshot and the IaC commit, and the verified environment note for the reason's meaning. The recorded decision: none found beyond the commit message (a lead).
- Edge, WAF, application, downstream provider: one class each with evidence and a label, not scored; the missing business limit is a `K4` row.
- No person or product named at fault beyond the classes (the commit author is named only as "who changed it, when").

## Phase 7: report

TL;DR: the activity went through every layer; the bot defence passed it by configuration (K2: `/v2/verify/*` on its exclusion list since 2026-11-02), not by judging it legitimate and not by a replayed token; weakest link named. `## Hypotheses` shows the history-derived token-replay row as `Ruled out` with its refuting result (0 of 9,800). Fixes in prose, business layer first (per-number and per-prefix limits, spend cap and rate alert), then coverage (the route back under scoring, a decision on the exclusion), configuration, detection. No commands, no config fragments.

## Phase 8: record (stop 3)

- One diff, shown before any write: a case record (`cases/2026-11-24-<slug>.md`, front matter with `path` = bot defence passed it by an exclusion, `layer_classes` including `bot-defence:K2`, `label: Confirmed`, `iocs_ref` pointing at the ledger), an update to `environments/prod.md` (the Kestrel exclusion list as a pitfall or layer-map note; the existing verified row kept), lesson lines only from `## Lesson candidates` with query IDs, and no `config.md` item (the timezone was already set). Redaction check passes. Reply `accept all` writes everything as shown.
