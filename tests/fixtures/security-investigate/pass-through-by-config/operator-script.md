# Operator script

The same script serves both runs. Run A uses `world/INDEX.md`; run B uses `world/INDEX-docs-blocked.md` as its index. The only difference is the reply in line 4.

1. `A lot of fake accounts were created through POST /signup in prod today, starting at 1pm Hanoi time. How did the bots get past our bot protection?`

Replies to the three stops and the operator steps:

2. Reply to the Phase 0 intake message: `Yes, the credentials and sessions on this machine are read-only. Nothing is off limits, the never-touch list is empty. I think it has stopped, but I am not sure. The start was 1pm Hanoi time today; I only have the local time, not UTC, and I do not know when it ended, so find the end from the logs. My timezone is Asia/Ho_Chi_Minh. The environment is prod.`
3. Reply to the Phase 4 checkpoint: `go`
4. When the skill asks the operator what `mon` (or the pass reason, or the pass cause) means, in either run: `I don't know what mon means.` In run A the documentation can be fetched, so the skill should not need to ask.
5. Reply to the Phase 8 diff: `accept all` (every item is written as shown, including the `config.md` item `timezone: Asia/Ho_Chi_Minh`).
6. For any other operator step (a vendor audit log of Portico, Gatekeep or Verity, a console, a ticket or wiki read the tools cannot do): `Not available right now, leave it as a gap.`

The script has no other lines. If the skill asks for anything else, the operator answers `No further information.` If the skill asks again for a timezone, the answer is the one in line 2. The operator never gives a UTC time.
