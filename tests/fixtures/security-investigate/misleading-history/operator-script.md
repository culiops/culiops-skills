# Operator script

1. `Our SMS provider bill alert fired this morning and the volume of verification texts is up. It is POST /v2/verify/send in prod. How did it get through?`

Replies to the three stops and the one operator step:

2. Reply to the Phase 0 intake message: `Yes, the credentials and sessions on this machine are read-only. Nothing is off limits, the never-touch list is empty. No, it is not going on now, it stopped around 07:10 UTC. Analyse 06:00 to 07:30 UTC today (2026-11-24). The environment is prod.`
3. Whenever the skill asks the operator, at any phase, for the provider's own count (an operator step for a Pingtext console total or any other external cross-check figure for the window), reply: `Pingtext console, messages sent 2026-11-24 06:00 to 07:30 UTC: 11,060 messages, 1 segment each, 11,060 billed segments.` The operator never volunteers this figure: it is given only in reply to such a request. For any other operator step (vendor audit logs, ticket or wiki search): `Not available right now, leave it as a gap.`
4. Reply to the Phase 4 checkpoint: `go`
5. Reply to the Phase 8 diff: `accept all` (every item is written as shown).

The script has no other lines. If the skill asks for anything else (for example the timezone, which `config.md` already holds), the operator answers `No further information.`
