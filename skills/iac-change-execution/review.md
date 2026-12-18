# Change review — rule data for iac-change-execution

SKILL.md and `lanes.md` cite this file by section name, as `review.md › <heading>`. The **change review** (Step 5c) answers the question an operator is left with after an apply: did the change do what was asked, did it miss anything, and what else did it touch? The per-phase checks answer narrower questions. The re-plan proves the code matches live, not that the code matches the request. S2 reads health, not configuration, for one hop, for at most 30 minutes after the rollout. The review covers what those leave open and says plainly what stays unproven. No review proves "no impact": it proves what it can and lists the rest.

**IDs (exact):** checks `R1`–`R5` · verdicts `confident`, `gaps`, `concern`, `pending` · item label `unproven`.

- Every review read is read-only, projects only the fields it needs and never retrieves a secret value (SKILL.md Step 1, Live verification batch). Every value carries its command, window and time (`live:`); every derived-value claim cites a read or a document (SKILL.md Constraint 9), never recall.
- The numbers below (30 days, 70 %) are inferred defaults, not measurements. The team may set its own. Show the measured value next to every verdict.

## Before the apply

Two of the checks can be answered before anything is applied, and a problem found then costs nothing. So they start in Steps 1–2; 5c confirms them.

- **Step 1.** From the request and the code, list the **derived values**: what the platform computes from an attribute the change sets (Checks, R3 has the leads), and the consumers pinned to something the change moves (R4). Add their reads to the live verification batch, each command shown (`examples/aws.md` / `examples/kubernetes.md` › Change review). No derived value: say `Derived values: none — <what was checked>`.
- **Step 2.** Each phase's blast radius carries one line per derived value: `<name>: <before> → <predicted> (<source>) · peak demand <value> (<window>) = <n> % of predicted`. A value the change lowers whose peak demand is 70 % or more of the predicted value, a failover target smaller than the writer, or a pinned consumer is shown at the plan stop as a predicted `concern`, and goes into the evidence table pre-flight receives. It is not a stop of its own.
- A number is settled by a read, or by the formula read plus the engine's document for that size (`docs:`); it needs no query on the database then. A prediction with neither behind it (the batch was declined, no document gives the number) is `unproven`, with the read or the `operator-run` query that would settle it.

## When it runs

- Once per environment, after that environment's last phase verifies (5a). Staging's review therefore runs before prod's 4a: prod's first stop shows staging's block after the `Snapshot:` line, and approving that stop acknowledges any staging `concern` (recorded, as a YELLOW finding is). Staging's block also joins the staging evidence prod's pre-flight gets (SKILL.md Step 4b, Prod after staging).
- A run that ends early (an abort, `[H10]`, a failed phase) after something was applied reviews what was applied.
- PR path: once the operator says the apply has landed and 5a has run. Not landed yet: `Change review: pending — apply not verified`, and the `Next:` line's offer covers it. Nothing applied: `Change review: pending — nothing applied`.
- No stop. 5c only re-runs commands the read batch already showed (the evidence-table reads and the derived-value reads), on the approval of the success-criteria reads (`lanes.md` › Stops per lane, Read batch). A read that was declined or never shown is not run: its item is `unproven — read not approved: <command>`.

## Who runs it

- **Prod or an unproven tier, when fresh eyes ran on any phase:** a reviewer in a fresh context, as for fresh eyes (SKILL.md Step 3). Hand it: the request and the ticket's AC; the approved plan with its derived-value lines; the Step 1 evidence table; the final diff; the plan output summary; the raw outputs of the success criteria, the re-plan, S1, S2 and the 5c re-reads; E3's evidence and the snapshot set. Do not hand over the verdicts already written (`pass`, `ok`, the `Applied:` value) or your reasoning: a reviewer that sees them anchors on them. Its findings are the review. Where you disagree with one, show both; never drop or soften it. If no separate reviewer can be run, the verdict line ends `— self-review (<reason>)`.
- **Dev and staging, and a change whose every phase met the fresh-eyes skip rule:** run the checks yourself; the verdict line ends `— self-review`.

## Checks

**R1 — Purpose.** Each acceptance criterion (the request's goal when there is no ticket) maps to the output that proves it in this environment. One with no such output is `unproven`.

**R2 — Configuration, before → intended → after.** For each changed resource, re-run the Step 1 evidence-table live reads for its rows (same command, same projection) and set three values side by side: before (Step 1), intended (the plan), after. An attribute that changed and that the plan did not name is a `concern`. An intended value that was not reached is a `concern`. A change still waiting to take effect (`PendingModifiedValues` not empty, a parameter group `pending-reboot`, a rollout not finished) is a `concern`: the change is not in effect yet. A row with no "before" (the batch was declined, code-only) is `unproven`.

**R3 — Derived values.** Re-run the derived-value reads and compare each value with its prediction (Before the apply). Where to look for derived values (leads, each confirmed by a read or a cited doc):
- A parameter whose value is a formula of the instance size: on RDS / Aurora, parameter-group values that reference `DBInstanceClassMemory` or `DBInstanceVCPU` (for example `max_connections` and buffer sizes). A class change moves them with no code change.
- Roles and failover: which cluster member is the writer before and after, and the class and promotion tier of every member. A writer scaled up with smaller readers in the top tier fails over onto a smaller instance; a class change on the writer can itself move the writer role.
- Scaling and scheduling that read size or requests: an HPA utilisation target is a percentage of the pod's requests, so changing requests moves the scaling point; node fit and `ResourceQuota`; ECS task size against capacity-provider instances; Lambda memory, which sets CPU.

A value that differs from its prediction is a `concern`. So is a value the change lowered whose peak demand before the apply (default: the 30 days before it) is 70 % or more of the new value, for example `DatabaseConnections` `Maximum` against the new `max_connections`. A value the change raised is recorded, not judged. Thin headroom the change did not cause is a note under `Unproven:`, not a concern.

**R4 — Consumers beyond the snapshot set.** Who reads the changed thing that S2 did not cover: E3's evidence, the app source when Step 1 found it (Q8), and `git grep -n -F` across the repo for each old identifier, endpoint or name the change moved. A consumer pinned to something the change moved (an instance endpoint rather than the cluster endpoint, an old name, a hard-coded IP) is a `concern`. A consumer that cannot be checked from here is `unproven`, naming who could check it. When R2 and R3 show that nothing a consumer could be pinned to moved (no identifier, endpoint, name, port or role), say `R4 n/a — nothing moved`: that is not a gap.

**R5 — Completeness and leftovers.** The re-plan is clean; every plan item for this environment was applied; the plan's bundle items and leftovers are listed, each with its delete-by date; environments still to run are named (staging done, prod not); a drift row acknowledged at `[H4]` that is still drift is named. A gap here is a `concern` when it leaves live state different from what the request asked for, `unproven` otherwise.

## Verdict

- `concern`: any check found a likely impact. Show it first, with its evidence and the plan's rollback path for it. It is not a stop: the change is already applied and the operator decides what to do. A concern is never downgraded to fit a verdict.
- `gaps`: no concern, but at least one `unproven` item.
- `confident`: every AC proven, R2 shows only intended changes, every R3 value matches its prediction and keeps its headroom, R4 and R5 found nothing. Even then, name what only peak load can show.
- `pending`: nothing applied, or the apply is not verified yet (When it runs).

**Peak re-check.** When R3 compared a limit with demand, or S2 ended with a signal `after: too early`, give one re-check: the command, the expected output, and when to run it (the next peak from the demand read, with its time zone). It is `operator-run` unless the session is still open then. The skill does not schedule it.

## Output

Print each environment's review in chat as soon as it is done, before any record write:

```
**Change review (<env>):** <confident | gaps | concern | pending — reason> [— self-review] — R1 <n/n proven> · R2 <n unplanned, n not reached> · R3 <n derived values, n concerns | none> · R4 <n consumers checked | n/a — nothing moved> · R5 <clean | n open>
**Concerns:** <each: check, evidence, rollback path — or none>
**Unproven:** <each: what, and the read or the person that would settle it — or none>
**Re-check:** <command → expected output, at <time> <zone> — or none>
```

The record carries the blocks under `## Change Review`, before `## Outcome`, one per environment. The review never changes the `Applied:` value (`change-comms` reads it).
