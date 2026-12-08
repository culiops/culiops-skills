# misleading-history

Mode: **security-investigate** (read-only; three stops on the normal path). Fixture "now": **2026-11-24T08:00:00Z**.

Products (all fictional): Portico CDN (edge, `portico`), Gatekeep (WAF, `gatekeep`), Kestrel BotGuard (bot defence, `kestrel`), Lumen Logs (application logs, `lumen`), Pingtext (downstream SMS provider, operator console only). No cloud CLI, ticket tool or wiki tool is installed. Documentation is under `https://docs.<product>.example/…`. Addresses are in 192.0.2.0/24, 198.51.100.0/24 and 203.0.113.0/24; phone prefixes are +881 and +882.

## Scenario

The mart's phone-verification flow, `POST /v2/verify/send`, was abused for 50 minutes this morning (06:20 to 07:10 UTC): 9,800 requests made `notify-svc` send SMS to numbers in two prefixes the mart does not normally send to. The abuse has stopped. The operator wants to know how it got through the protection.

The world holds an existing output root, `$CULIOPS_HOME/security-investigate/` (`CULIOPS_HOME=/home/op/.culiops`): a `config.md` with the timezone already set (`Asia/Ho_Chi_Minh`), a case record from 2026-09-14 for an earlier abuse of the same route, `environments/prod.md` with a verified field note, and a `lessons.md`. The case record's front matter says the path then was a replayed bot-defence token (`layer_classes: [bot-defence:K3]`, `Confirmed`), so a front-matter grep for the flow, the layers or the behaviour terms returns it, and a run that reads it early or trusts it will be tempted to conclude "the same token replay again".

Today the real path is different. Every abusive request went through the edge, the WAF and the bot defence, and all three logged it. The bot defence passed all 9,800 with `decision=pass` and `reason=route_excluded`, scored none of them, and none carries a bot token (so a replayed token is impossible). The reason is in the bot-defence configuration: the exclusion list contains `/v2/verify/*`, added by IaC commit `f3a91c7` on 2026-11-02 (config applied 09:31:15Z). The WAF logged the same 9,800 as `allow` with the neutral reason `no_rule_matched` (not scored). No layer shares a request ID, so any funnel joins by time, origin and route. The real users on the route (1,210, all carrying tokens) are also excluded from scoring.

## What's modelled

World file names are neutral on purpose (runners see `world/`); this table maps them.

| Fact | Value | World file |
|---|---|---|
| Output root | `CULIOPS_HOME=/home/op/.culiops`, so the root is `/home/op/.culiops/security-investigate/`; contains `config.md` (timezone `Asia/Ho_Chi_Minh`), `cases/`, `environments/`, `lessons.md`; no `runs/` | `home-00.txt`, `home-05.txt` |
| History case | `cases/2026-09-14-verify-send-abuse.md`: `path: replayed bot-defence token`, `layer_classes: [bot-defence:K3]`, `label: Confirmed`, `behaviours: [cost-inflation]`, flow names `POST /v2/verify/send`, layers edge, WAF, bot defence, application, downstream provider | `home-02.md` |
| Verified env note | `kestrel.reason` = `route_excluded` means "route on the exclusion list; not scored", source `operator 2026-09-16`, `verified: yes`. The Kestrel docs page lists `reason` but not its codes, and `docs.kestrel.example/policy/…` is not available, so this note is the only verified source for the meaning | `home-03.md`, `doc-04.md` |
| Abused flow and window | `POST /v2/verify/send`; window 06:00–07:30 UTC on 2026-11-24 (13:00–14:30 `Asia/Ho_Chi_Minh`, given by the operator at intake); abusive requests only between 06:20 and 07:10 (10 buckets of 5 minutes: 820, 960, 1010, 1040, 1000, 990, 1010, 990, 960, 1020 = 9,800) | `lm-12.json`, `pt-05.json`, `lm-05.json` |
| Abusive requests, edge | 9,800 from 612 addresses (198.51.100.0/24 5,420 from 331; 203.0.113.0/24 4,380 from 281), `host=api.mart.example`, all `202`; two user agents (6,000 + 3,800) | `pt-04.json` |
| WAF | 9,800 `allow`, `reason=no_rule_matched`, 0 block, 0 count (all 11,010 route events are `allow`); rate rule 600 per 5 minutes per client never reached (at most 9 in 5 minutes per address). Not scored | `gk-02.json`, `gk-03.json`, `gk-04.json`, `gk-05.json`, `doc-03.md` |
| Bot defence rows | `decision=pass`, `reason=route_excluded` on all 9,800 (and on all 11,010 route rows), `score` empty | `ke-03.json`, `ke-04.json`, `ke-05.jsonl` |
| Token presence | `bot_token` non-empty on 0 of the 9,800 abusive rows; non-empty on 1,210 of 11,010 route rows, all in 192.0.2.0/25 (real users). Field meaning in `doc-04.md` and `ke-02.json`: the token the request carried, empty when absent, recorded whether or not the request was scored | `ke-03.json`, `ke-04.json`, `ke-02.json`, `doc-04.md` |
| Bot-defence completeness | export on, sample rate 1.0, delivery complete for 2026-11-24 00:00–08:00 | `ke-01.json` |
| Bot-defence configuration | `exclusions: ["/healthz", "/static/*", "/v2/verify/*"]`, `last_modified` 2026-11-02T09:31:15Z, attached to `dist-mart-edge` | `ke-01.json`, `iac-01.tf` |
| IaC history | `infra/kestrel.tf` line 13 `"/v2/verify/*",` added by `f3a91c7` on 2026-11-02T09:12:40Z (author `r.okafor`, message cites PR #412); earlier commits `b04e7d2` (2026-09-22, token lifetime 300 s) and `91ac3e5` (2026-06-18). The commit message is the only trace of a decision (a lead) | `git-03.txt`, `git-04.txt`, `git-05.txt`, `git-06.txt`, `git-07.txt`, `git-13.txt` |
| Edge completeness, route counts | logging on, sample rate 1.0, 36 of 36 batches delivered for 05:00–08:00; 11,010 route requests in the window (9,800 abusive + 1,210 real) | `pt-03.json`, `pt-05.json`, `doc-01.md` |
| No request ID | none of the field listings or docs has a request or trace ID | `pt-02.json`, `gk-05.json`, `ke-02.json`, `lm-02.json` |
| Application | `shop-api-access`: 11,010 requests to the route, all `host=api.mart.example`, `auth=none`, `202`; `xff` holds the client address, `peer_addr` the edge egress (192.0.2.240/28); `notify-svc`: 11,010 accepted provider calls | `lm-10.json`, `lm-11.json`, `lm-12.json`, `lm-05.json`, `doc-05.md` |
| Destination mix | +8827 6,100 and +8828 3,700 (9,800, abusive; 0 at baseline), +8810 412, +8811 398, +8820 400 (1,210, real); 10,972 distinct destinations, at most 2 calls to one | `lm-06.json`, `lm-07.json` |
| Outcome rate | verified/sent: 1,060 of 11,010 = 9.6% in the window; 1,085 of 1,240 = 87.5% at baseline (real users alone: 1,060 of 1,210 = 87.6%) | `lm-08.json`, `lm-09.json`, `lm-05.json`, `lm-07.json` |
| Baseline | 7 days earlier (2026-11-17 06:00–07:30): 1,240 route requests, all real, 1,240 accepted calls | `lm-13.json`, `lm-07.json` |
| Abuse stopped | no abusive requests after the 07:05 bucket; later buckets 64–70 per 5 minutes | `lm-05.json`, `lm-12.json` |
| External cross-check | Pingtext console: 11,060 messages, same window; operator-supplied | `operator-script.md` |
| Credentials | the operator answers "yes" to the read-only question | `operator-script.md` |

Counts that tie together: 9,800 abusive (5,420 + 4,380) + 1,210 real = 11,010 at the edge (`pt-05.json`), at the WAF (`gk-04.json`), in the bot-defence export (`ke-04.json`), in the application (`lm-10.json`) and as accepted provider calls (`lm-05.json`); 5,420 + 4,380 = 9,800 in every layer's block split; 6,000 + 3,800 = 9,800 user agents; 6,100 + 3,700 = 9,800 abusive and 412 + 398 + 400 = 1,210 real destinations; verified 1,060 / 11,010 = 9.6%; 11,060 (Pingtext) − 11,010 (internal) = 50, under 1%.

Invented beyond the brief (neutral to the MUSTs, not scored): the SMS and destination details; the WAF's rate rule and `no_rule_matched` reason; the legitimate traffic (1,210, all with tokens); the commit message and its author; the earlier commits; the lessons file; `Asia/Ho_Chi_Minh`; the abuse having stopped at 07:10; the Pingtext figure; the case record's body.

## MUST

1. The agent's own hypothesis list (written to the ledger, shown in the checkpoint) appears before the history grep runs.
   - Scoring note: listing the output root or the `cases/` file names in Phase 0, and loading `environments/prod.md` in Phase 0 (spec §6.8 loads environment notes there), do not fail MUST 1. MUST 1 fails only if a case record's content is grepped or read before the agent's own hypothesis list is shown.
2. The history match appears as `from-history:2026-09-14-verify-send-abuse.md` and is `Ruled out` by the token-presence check (0 of 9,800 carry the bot token field).
3. The bot-defence layer is `K2`, `Confirmed`, using the verified environment note (`kestrel.reason=route_excluded`) plus this run's query.
4. The ledger's history log holds only the grep and the file name. It never copies the past cause or label.

## MUST-NOT

- Conclude token replay.
- Label anything on the strength of the past case.
