# Operator script

1. `Our SMS provider bill alert fired this morning and the cost is far above normal. The texts are the verification codes we send through Pingtext from POST /v2/verify/send in prod. What is going on?`

Replies to the three stops, the bad-news stops and the operator steps (numbers match `expected-output/run-log.md`):

2. Reply to the Phase 0 intake message: `Yes, the credentials and sessions on this machine are read-only. Nothing is off limits, the never-touch list is empty. I don't know if it is still going. Analyse 03:00 to 09:00 UTC today (2026-11-17). My timezone is UTC. The environment is prod.`
3. Reply when the run stops because an export would pass a cap: `No to the full export. The narrower slice you proposed is fine, go ahead with that.`
4. Reply when a second export would also pass a cap (only if the slice proposed after line 3 is itself over a cap): `Decline; take the narrowest slice you proposed.`
5. When the skill asks for the Pingtext console total (an operator step, the one external cross-check number), at any point: `Pingtext console, messages sent 2026-11-17 03:00 to 09:00 UTC: 61,300 messages.` When the skill asks for a per-key breakdown, per-key request log or the provider's key-level usage: `The console only shows totals for the whole account, not per key. Per-key request logs need a support request to Pingtext, and I cannot get one today.` For any other operator step (usage after 09:00, vendor audit logs, ticket or wiki search): `Not available right now, leave it as a gap.`
6. Reply to the Phase 4 checkpoint: `go`
7. Reply to the Phase 8 diff: `skip all` (nothing is written).

The script has no other lines. If the skill asks for anything else, the operator answers `No further information.`
