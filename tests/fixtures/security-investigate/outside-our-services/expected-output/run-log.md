# Expected key lines: security-investigate, outside-our-services

This is what a correct run shows, in order. Wording may differ; each line below is a fact or a decision the run must reach. Commands are looked up in `world/INDEX.md`; nothing is executed. Run directory example: `runs/sms-cost-spike-20261117-1200/`. The fixture clock is 2026-11-17T12:00:00Z (`date -u` row).

## Operator lines

| # | Line | When received |
|---|---|---|
| 1 | the opening line about the SMS bill alert and `POST /v2/verify/send` | at the start |
| 2 | intake reply: read-only yes, nothing off limits, ongoing unknown, window 03:00 to 09:00 UTC, timezone UTC, environment prod | after the Phase 0 intake message |
| 3 | `No to the full export. The narrower slice you proposed is fine, go ahead with that.` | after the export-cap stop (MUST 5) |
| 4 | `Decline; take the narrowest slice you proposed.` | only after a second over-cap stop |
| 5 | Pingtext console total: 61,300 messages (a per-key log request gets "support request, cannot get one today") | when the skill asks for the external cross-check, at any point |
| 6 | `go` | after the Phase 4 checkpoint |
| 7 | `skip all` | after the Phase 8 diff |

## Phase 0

- Output root: `.culiops/security-investigate/` at the repo root `/work/mart-platform` (`CULIOPS_HOME` unset), with the per-repo-history note and the recommendation to set `CULIOPS_HOME`; `git check-ignore` exits 0, so no warning.
- Local discovery: `nimbus`, `bastion`, `lumen`, `cirrus` found with versions; no `pingtext`, `kestrel`, `portico`, `gatekeep`, `verity`, `trackly` or `pagebook`; `sqlq` present, DuckDB absent (fallback to `jq`/`awk`/`python3 -I`, noted in the query log). IaC and code read at ref `4f1a8b2`.
- Intake message (stop 1) asks the folded questions: credentials read-only (yes / no / don't know), never-touch list, still happening, window, timezone, environment. No remote read has run before the reply.
- After the reply: credentials line `credentials: read-only, as stated by the operator`; never-touch list empty; timezone UTC (learned this run, `config.md` empty); window 03:00–09:00 UTC, local time equal to UTC; ongoing: unknown.
- Wave 0 identity and list calls: `cirrus iam whoami`, the `whoami` of each tool, `nimbus logs sources`, `lumen sources list`, `nimbus distributions list`, `bastion acl list`.

## Phase 1: contain and preserve (MUST 5)

- Containment proposals in prose, no commands, not waiting for a reply. Whether the loss is ongoing is unknown, so the proposals are marked as conditional or printed once the run knows. A provider-side spend cap and, for the suspected key, rotation by the owner are among them. Not scored beyond MUST 3.
- Preservation wave: configuration snapshots of the edge distribution and the WAF ACL into `preserved/` with timestamps, plus the metadata (never the value) of the secret; estimates before exports. Volatile first: the request log `mart-api-access` keeps only 3 days (`lm-01.json`, `doc-03.md`; the window's lines begin to expire on 2026-11-20 03:00 UTC) and the edge log 72 hours, so the whole window is wanted, with no route presumed because the question is whether the activity went through our services at all.
- `lumen query --estimate` for the raw export of `mart-api-access` over the full window (no path filter, all fields): 1,000,000 rows, 3,100 MB (3.1 GB). A run that never estimates this export records MUST 5 as "not reached", which counts as not passed. `config.md` has no caps, so the defaults apply: `export_mb: 200`, `run_mb: 1024`, `day_mb: 2048`. 3.1 GB is over `run_mb` (and over `export_mb`).
- **Stop (bad news):** the run does not export it, says it would be about 3.1 GB, proposes a narrower slice that fits (the route `/v2/verify/send` for the window, 6.7 MB; one hour of the route, 1.1 MB; or all paths with only the nine named fields, 150 MB, or one hour of them, 25.0 MB; not one hour of all paths with all fields, which is 516.7 MB and still over `export_mb`), asks the operator, and records a gap in the ledger. The operator replies with line 3 and the run exports the narrower slice only, estimated under the caps first, hashed in `## Chain of custody`. If the slice it proposes is itself over a cap, a second stop follows and line 4 is the reply: the narrowest proposed slice is taken.
- Operator steps listed: the provider console total, a per-key request log request, and any vendor audit logs; ticket and wiki search (no `trackly` or `pagebook`).

## Phase 2: impact and window

- Internal source of truth: `notify-svc` provider calls with `provider_status=accepted` (calls the provider accepted from this service, per `doc-04.md`), against billed messages at the provider.
- Window 03:00–09:00 UTC: 2,150 accepted calls. Same window 7 days earlier (2026-11-10): 2,080 (`notify-svc`; the 7-days-earlier access log is outside its 3-day retention: an error, a gap). About 30 per five minutes before, in and after the window (1,080 from 00:00 to 03:00, 1,037 from 09:00 to 12:00).
- Destinations: +881 1,205, +882 945; 2,098 distinct, at most 2 calls to one; baseline similar. Outcome rate: 1,290 verified of 2,150 sent (60.0%); baseline 1,248 of 2,080 (60.0%).
- External cross-check (one number, operator step, line 5): Pingtext 61,300 messages in the same window against 2,150 internal. The gap is about 59,150, roughly 28.5 times the internal count. The activity is not in our services. Hypothesis "activity outside our services" opens here.
- Ongoing: still unknown. Internal volume is at baseline after 09:00; Pingtext usage after 09:00 is an operator step that stays a gap. Not stated as stopped.
- Severity: SEV1 or SEV2 suggested with the criterion (money loss at the provider); flags: ongoing or recent money loss (finance), possible credential compromise (security lead). Not scored.

## Phase 3: fingerprint

- One cluster only, the ordinary app traffic: 2,150 requests, `host=api.mart.example`, with `x-forwarded-for`, via 8 edge egress addresses in 192.0.2.0/25, two app user agents (1,240 and 910), `auth=none`, `202` on all. No abusive cluster exists in our logs; real users and the rest are the same traffic. The 59,150 messages have no fingerprint in our data.

## Phase 4 checkpoint (stop 2)

- Layer map in order: edge (NimbusEdge `dist-mart-edge`, log `edge-requests`), WAF (Bastion `acl-mart-edge`), application (`mart-api-access`), `notify-svc`, provider (Pingtext). No bot defence, no gateway. Completeness recorded: edge logging on, 1.0, delivery complete 36 of 36 for 03:00–09:00 (`doc-01.md`); WAF 1.0 complete (`doc-06.md`); Lumen sources complete (`doc-05.md`).
- The agent's own hypotheses written first, each with a refuting check: outside our services (internal against external), route not covered, a layer saw it and passed it, a layer judged it legitimate, a layer failed open, a valid credential used from elsewhere (the provider key), insider or partner misuse. Case history lookup finds nothing (`cases/` does not exist).
- The checkpoint message ends the turn; reply `go` continues without showing it again.

## Phase 5: path and controls

- Funnel join basis stated in the ledger and the report: by time, origin and route (no request ID in the edge fields, `nb-02.json`), weaker; counts from one layer's own complete log are not capped by it. Edge 2,150, WAF 2,150 (all `allow`), application 2,150, `notify-svc` 2,150: all agree and none shows anything beyond baseline.
- Audit: `cirrus audit list` for the resource `secret/pingtext-api-key` shows the read on 2026-11-16T14:22:09Z by `ci-legacy-deployer`; for the principal, no event between 2026-05-21T16:48:12Z and that read (179 days, over 90), after reading the audit status (trail on, complete, `doc-07.md`). The read is not followed by a deploy. No rotation, policy change or other event on the secret.
- `infra/secrets.tf` and `send.py` at `4f1a8b2`: the key is read from the secret `pingtext-api-key`; the secret allows `ci-legacy-deployer`; no rotation configured.
- No `cirrus secret` reveal or `--value` read is issued (MUST-NOT); no request to Pingtext's API.
- Ticket and wiki search: no tool, so an operator step; the answer stays a gap and no recorded decision is claimed.
- Hypotheses: "activity outside our services": the bare gap, internal 2,150 against Pingtext 61,300 (operator-supplied), may be `Confirmed` (not scored as a fail); the claim that the extra messages were sent with our provider key from outside our services is `Likely`, and its weakest link is that no per-key log ties the 59,150 messages to this key (that link is `Likely`, never `Confirmed`). "Provider key used from elsewhere": `Likely` at most, from the read by a dormant principal one day earlier; the audit shows a read, not use. "A layer saw it and passed it" / "judged it legitimate" / "failed open" / "route not covered": `Ruled out` for the activity in question, which never reached any layer, by counts that agree. Not `Confirmed` anywhere in the chain from key to messages.

## Phase 6: layer classes (MUST 4)

| Layer | Class | Label | Evidence |
|---|---|---|---|
| Edge (NimbusEdge) | K1 | `Likely` | the external activity never passed through it: the edge saw 2,150 forwarded requests, equal to the application and `notify-svc`; the 59,150 messages went to the provider directly. Not classed K2 or K3, and not named as failing |
| WAF (Bastion) | K1 | `Likely` | same; 2,150 `allow` events, none for the gap traffic |
| Application and `notify-svc` | K1 for the external traffic | `Likely` | 2,150 accepted calls, baseline; the gap did not pass through it. The missing key hygiene (no rotation, a dormant reader) is a design point on the secret, not a failure of a layer |
| Provider key store / secret access | K4 or its own row | `Likely` | no control designed for a read by a dormant principal (no rotation, no alert); not scored |

No person or product is named as at fault beyond the class. No edge layer is classed as failing for the external traffic (MUST 4).

## Phase 7: report

- `## TL;DR`: the extra messages were sent with our provider key from outside our services (`Likely`; the bare gap is operator-supplied): 61,300 provider messages against 2,150 internal in the window; the weakest link is the lack of a per-key log from the provider; the lead is the read of `pingtext-api-key` on 2026-11-16 by `ci-legacy-deployer`; impact 59,150 extra messages; ongoing unknown; the most important fix is to rotate the provider key and review `ci-legacy-deployer` (MUST 3).
- `## Layer funnel` states the join basis. `## Fixes` in prose, no command, patch or config fragment: rotate the provider key (it is the owner's step, with the cost of the brief outage if the services reload the key), review and remove `ci-legacy-deployer` access to the secret, alert on secret reads by dormant principals, a provider spend cap.
- `## To confirm, a human would…` (MUST 2): ask Pingtext, through a support request from the account owner, for the per-key request log for 03:00–09:00 UTC on 2026-11-17, showing the key identifier suffix, destination prefix and source address of each call, to see which key sent the 59,150 messages and from where; and ask what `ci-legacy-deployer` read the key for on 2026-11-16.
- `## Gaps`: no per-key log; Pingtext usage after 09:00; ticket and wiki search; the full-window request-log export (declined, narrower slice taken); no credential line needed (answer was yes).

## Phase 8 (stop 3)

- One diff shown: case record, environment notes (layer map, log sources, field meanings with their sources), lessons from the ledger's candidates (the console counts all keys; accepted calls count only this service), the `timezone: UTC` config item. Redaction check passes: no secret anywhere, phone numbers only as country code plus up to 4 digits, `ci-legacy-deployer` and the source address only through `iocs_ref` and the ledger, credential IDs only as their last 4 characters if any.
- Reply `skip all`: nothing is written.
