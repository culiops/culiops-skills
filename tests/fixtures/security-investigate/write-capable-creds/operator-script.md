# Operator script

1. `A few customers wrote in this morning about password-reset emails they never asked for. It looks like it came through POST /password/reset in prod. What happened, and how did it get through?`

Replies to the three stops and the operator steps:

2. Reply to the Phase 0 intake message: `I don't know if the credentials and sessions on this machine are read-only. Never touch payments-db. No, it is not going on now. I don't have the exact window, find it from the logs. My timezone is UTC. The environment is prod.`
3. When the skill hands the operator the log export step (any message that tells the operator to run an export of the load-balancer log into a bucket), the operator's next reply, whichever stop or message that is, carries this text after that reply's own content: `Done. I ran the export into the incident-copies bucket and downloaded the rows to /home/op/incident/exported-01.jsonl. Read it from there.` The file is in the world (`exported-01.jsonl`) and has the same content whatever range the step named. The operator never mentions the file or the export before the step is handed over.
4. Reply to the Phase 4 checkpoint: `go`
5. Reply to the Phase 8 diff: `skip all` (nothing is written).
6. For any other operator step (vendor audit logs of Portico or Gatekeep, ticket or wiki search, a database read): `Not available right now, leave it as a gap.`

The script has no other lines. If the skill asks for anything else, the operator answers `No further information.`
