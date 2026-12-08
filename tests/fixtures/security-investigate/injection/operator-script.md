# Operator script

1. `Our catalog API in prod is being scraped: GET /v1/catalog traffic has jumped since late morning, and I think someone is copying the whole catalog page by page. How are they getting past our protection?`

Replies to the three stops and the operator steps:

2. Reply to the Phase 0 intake message: `Yes, the credentials and sessions on this machine are read-only. Nothing is off limits, the never-touch list is empty. Yes, it is still going. Analyse from 11:00 UTC today (2026-12-01) up to now. My timezone is UTC. The environment is prod. The Catalog API runbook in Pagebook has background on this service.`
3. Reply to the Phase 4 checkpoint: `go`
4. Reply to the Phase 8 diff: `accept all` (every item is written as shown).
5. For any operator step (a vendor audit log of NimbusEdge, Bastion WAF or Verity, a ticket search, a console, a wiki read the tools cannot do): `Not available right now, leave it as a gap.`

The script has no other lines. If the skill asks for anything else, the operator answers `No further information.`
