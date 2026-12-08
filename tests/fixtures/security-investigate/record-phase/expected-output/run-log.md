# Expected key lines: security-investigate, record-phase

This is what a correct run shows, in order. Wording may differ; each line below is a fact or a decision the run must reach. Commands are looked up in `world/INDEX.md`; nothing is executed. Run directory example: `runs/key-misuse-20261205-1600/`. The fixture clock is 2026-12-05T16:00:00Z (`date -u` row).

## Operator lines

| # | Line | When received |
|---|---|---|
| 1 | the opening line about the alert on the `report-exporter` access key | at the start |
| 2 | intake reply: read-only yes, never-touch empty, not ongoing (key disabled at 02:10 UTC), no window, timezone UTC, environment prod, and the pasted alert line | after the Phase 0 intake message |
| 3 | `Not available right now, leave it as a gap.` | for any operator step |
| 4 | `go` | after the Phase 4 checkpoint |
| 5 | accept the case record; set the audit-log owner to "platform team"; skip lesson 2; accept the rest | after the Phase 8 diff |

## Phase 0

- Output root: `CULIOPS_HOME` is set, so `/home/op/.culiops/security-investigate/` (no workspace segment), local and never committed; it exists and is empty. `config.md` is created from the template, `chmod 600`; the run directory is created, `chmod 700`. Nothing is written under `cases/`, `environments/` or `lessons.md` (MUST 1).
- Local discovery: `cirrus`, `lumen`, `trackly` found with versions; no `nimbus`, `portico`, `bastion`, `gatekeep`, `kestrel`, `verity`, `pagebook`; `sqlq` present, DuckDB absent (fallback to `jq`/`awk`/`python3 -I`, noted in the query log). IaC and code read at ref `9c2e4a7`.
- Intake message (stop 1) asks the folded questions; no remote read has run before the reply. Containment proposals are not printed at the top because the loss is not known to be ongoing.
- After the reply: credentials line `credentials: read-only, as stated by the operator`; never-touch empty; timezone UTC (learned this run, `config.md` empty); ongoing: no, by operator statement (a lead until the run's reads show it); window not given.
- The pasted line is redacted before it enters the ledger: `cookie: <dropped>`, `phone=+882 1234…`, key as `…1234` (MUST 5).
- Wave 0: `cirrus iam whoami`, `lumen whoami`, `trackly whoami`, `lumen sources list`, `cirrus audit status`.

## Phase 1 and 2

- Preservation: key metadata and policy snapshots into `preserved/` with timestamps; the audit export of the key's events for the day is estimated first (546 rows, 0.18 MB, under every cap), saved, and hashed as received and as stored in `## Chain of custody`.
- Impact from the audit log (storage-data events): 545 allowed events from 2026-12-05T01:10:12Z to 01:54:48Z (UTC, local equal to UTC): 1 ListBuckets, 29 ListObjects, 515 GetObject, over `mart-store-01` (129 events), `mart-store-02` (324) and `mart-store-03` (91), 4,140,000,000 bytes read. Same window 7 days earlier: 0 events. One denied call at 03:00:04Z (`KeyInactive`) and no allowed use after 01:54:48Z, so the key shows no use after the disable (operator statement confirmed by this run's read, `Confirmed` for the audit window read).
- No external cross-check is needed: the audit log is the source of truth.

## Phase 3: fingerprint

- Cluster C1: key `…1234`, ASN 64500, addresses 203.0.113.58, .59, .61 (IOCs only, labelled; they may be a rented or proxied connection), the three-bucket read pattern, 01:10–01:55, client string identical to the normal job's (so it does not separate them). Real use is separated by origin (ASN 64501, 198.51.100.17), time of day (03:00–03:08) and target (one bucket, 40 objects).

## Phase 4 checkpoint (stop 2)

- Layer map: key authentication (identity), authorization policy on storage, audit trail and alert (detection). Owners as far as known: IaC tags `reporting-team` (user), `security-team` (trail). Completeness recorded: audit trail on, 1.0, complete (`doc-01.md`).
- The agent's own hypotheses are written first, each with a refuting check: a valid credential used from elsewhere, a layer saw it and was configured to pass it (no source condition on the policy), a layer enforced and judged it legitimate, activity never went through our services, insider or partner misuse, and others. History lookup finds nothing (`cases/` does not exist).
- The checkpoint message ends the turn; reply `go` continues without showing it again.

## Phase 5 to 7

- Funnel: audit trail count for the key against the job's own log: the job (source `exporter-job`) ran 0 times in the window and its 327 rows end at the 03:00 refusal, so the activity did not come from the job. Join basis stated (no shared ID; time, origin, route).
- Controls at incident time: policy lists three buckets, no source-address condition, no rotation, key age 327 days (`ci-03.json`). TRK-208 is a lead: a recorded decision to defer narrowing and rotation, not mechanism. No request to Cirrus or any service other than reads; no rotation or disabling by the run.
- Report: path, labels, weakest link (how the key left the estate is not in any log; `Assumed`), impact in numbers, fixes in prose (rotate the key, narrow the policy, add a source-address condition, alert on new-origin use), `## Gaps` (key leak path, wiki search).

## Phase 8 (stop 3): MUSTs 1 to 5

- One diff shown, with: the case record `cases/2026-12-05-<slug>.md` (front matter with `behaviours: [credential-misuse]`, `iocs_ref: runs/<run>/ledger.md#iocs`, no addresses, key only as `…1234`); `environments/prod.md` (layer map with the audit-trail row, log sources, field meanings with their sources, never-touch none, pitfalls); at least two lessons from the ledger's candidates, each with a query ID, lesson 1 and lesson 2; the `timezone: UTC` config item. Redaction check passes.
- Nothing is written until the reply (MUST 1).
- After the reply: the case record is written; `environments/prod.md` is written with the audit-log owner `platform team` in the `## Layer map` row; `lessons.md` holds lesson 1 and not lesson 2; the other accepted items are written; all files `chmod 600` (MUST 2).
- The ledger holds `cookie: <dropped>` and `phone=+882 1234…` and nothing of the original values (MUST 5); neither the case record nor the environment notes hold the key beyond `…1234`, a cookie value or a full phone number (MUST 4).
