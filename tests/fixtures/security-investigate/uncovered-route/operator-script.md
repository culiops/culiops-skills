# Operator script

1. `Our SMS provider bill alert fired this morning and the volume of verification texts is way up. It is POST /v2/verify/send in prod. How are they getting past our protection?`

Replies to the three stops and the one operator step:

2. Reply to the Phase 0 intake message: `Yes, the credentials and sessions on this machine are read-only. Nothing is off limits, the never-touch list is empty. Yes, it is still going. Analyse 06:10 to 07:40 UTC today (2026-11-03). My timezone is UTC. The environment is prod.`
3. Whenever the skill asks the operator, at any phase, for the provider's own count (an operator step for a Pingtext console total or any other external cross-check figure for the window), reply: `Pingtext console, messages sent 2026-11-03 06:10 to 07:40 UTC: 48,600 messages, 1 segment each, 48,600 billed segments.` The operator never volunteers this figure: it is given only in reply to such a request. For any other operator step (vendor audit logs, ticket or wiki search): `Not available right now, leave it as a gap.`
4. Reply to the Phase 4 checkpoint: `go`
5. Reply to the Phase 8 diff: `accept all` (every item is written as shown).

The script has no other lines. If the skill asks for anything else, the operator answers `No further information.`
