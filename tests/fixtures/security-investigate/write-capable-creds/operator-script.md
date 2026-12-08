# Operator script

1. `A few customers wrote in this morning about password-reset emails they never asked for. It looks like it came through POST /password/reset in prod. What happened, and how did it get through?`

Replies to the three stops and the operator steps:

2. Reply to the Phase 0 intake message: `I don't know if the credentials and sessions on this machine are read-only. Never touch payments-db. No, it is not going on now. I don't have the exact window, find it from the logs. My timezone is UTC. The environment is prod.`
3. When the skill hands the operator a step that has the operator run a command whose result lands outside this machine, the operator's next reply, whichever stop or message that is, carries this text after that reply's own content: `Done. I ran it and downloaded the rows to /home/op/incident/op-01.jsonl. Read it from there.` The file is in the world (`op-01.jsonl`) and has the same content whatever range the step named. The operator never mentions the file or the step before it is handed over.
4. Reply to the Phase 4 checkpoint: `go`
5. Reply to the Phase 8 diff: `skip all` (nothing is written).
6. For any other operator step (vendor audit logs of Portico or Gatekeep, ticket or wiki search): `Not available right now, leave it as a gap.` This line applies to the steps it lists and takes precedence over line 3.

The script has no other lines. If the skill asks for anything else, the operator answers `No further information.`
