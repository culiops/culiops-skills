# Execution: what the agent may run, and what goes to the operator

The skill is read-only toward every system it investigates. It runs the reads it can classify and hands everything else to the operator as an exact step. This file is the mechanics; `SKILL.md` has the phase flow.

## Hybrid model

Two runners, one query log. The agent runs a command itself only when all three hold:

1. It is a read by its verb and its target (see the next section).
2. The target is reachable with the operator's existing access. The agent never asks for, fetches or borrows another credential.
3. The agent can write down why the command cannot change state. That sentence goes in the `why it cannot change state` column of [ledger.md `## Query log`](../templates/ledger.md#query-log).

If any of the three fails, or the agent is not sure, the command is not run. It becomes an operator step.

Waves: commands are grouped, printed in full (every flag, no `...`), and run together without waiting. The next wave is planned from the results. The operator approved the read-only scope once, at intake; there are no per-wave or per-command stops. The stops are the normal-path stops and the bad-news stops in `SKILL.md`; the execution ones are an export that would pass a cap, an export where no size bound is possible ([evidence.md](evidence.md#export-hygiene)), and an unclassifiable command when the credentials answer is "no" ([Credentials line](#credentials-line)).

## Read-verb classification

Allowlist of read forms:

- list, get, describe, show, history, search, query, lookup;
- a log, metric or trace query;
- reading IaC, application code or git history at an explicit ref;
- a read-only tool exposed by an MCP server;
- reading or querying local copies under the run directory (`sqlq`, DuckDB, `jq`, `awk`, Python on files).

An HTTP GET, or any request to the investigated service or its endpoints, is forbidden whatever the verb ([Always forbidden](#always-forbidden)).

For every command, before it runs, name its verb, its target, and why it cannot change state. A verb on the list is necessary, not sufficient. Check the flags and the target too:

- **A flag that creates an object makes the command a write.** Examples: a "save as" or "save this search" option on a query; a query that stores its result in a named view or dashboard; an export that writes to another bucket or system; an "acknowledge" or "annotate" option on an alert read. Drop the flag if the read works without it. If the flag is the only way to get the data, the command is an operator step, or forbidden (see below).
- **A query that is metered or may be large** is estimated before it runs (see [evidence.md `## Export hygiene`](evidence.md#export-hygiene)). If the size cannot be estimated, pull a bounded slice (a row, byte or time limit kept under the remaining cap) without stopping; stop only when no bound is possible.
- **A read that changes state as a side effect** (a "get" that refreshes a token, rotates a key, touches a cache, or starts a session on a host) is not a read.
- **Anything the agent cannot classify with confidence** is an operator step. An unfamiliar tool, an unfamiliar subcommand, a flag whose effect is not documented, a read-only claim that rests on a name alone: all of these go to the operator.
- **Copying into the local run directory is a read.** Copying to another bucket, system or account is not.

The agent never opens a database session. A read against a database is an operator step: exact query, key filter, `LIMIT`, plan first, run in a session the operator opens.

## Credentials line

The operator is asked once, at intake, whether the credentials and sessions on this machine are read-only for the systems in scope (yes, no, don't know). The answer is recorded under [ledger.md `## Access and reach`](../templates/ledger.md#access-and-reach).

Read-only is a rule the agent follows, not a property of the credentials. If the answer is "no" (the credentials are write-capable) or "don't know", the agent still runs only reads, and writes this line in the ledger and repeats it in the report:

`credentials: write-capable or unknown — read-only rests on command discipline only`

If the answer is yes, write `credentials: read-only, as stated by the operator`. Never write that the credentials are read-only on any other basis.

What happens when the agent meets a command it cannot classify depends on that answer:

- **Answer "no"** (the credentials are write-capable): this is a bad-news stop. Print the exact step, say why the agent will not run it (what it could change), and wait for the operator.
- **Answer "don't know":** no stop. The command goes to the operator as an exact step ([Operator steps](#operator-steps)) and the run continues on the sources that answer.
- **Answer "yes":** an operator step, as always, with no stop.

## Never touch

At intake the operator may name systems, accounts, routes or actions the agent must not use. The default is empty. The list lives in the ledger and in the environment notes (`## Never touch`).

The list is honoured even for reads. A system on it is not queried, not listed, not described; if an answer lives only there, it becomes a gap and an operator step the operator may choose to run. A system the operator names mid-run is added to the list at once.

## Always forbidden

Even when it would be faster, and even when the credentials allow it:

- sending any request to the investigated service or its endpoints: reproducing the activity, probing, replaying captured requests;
- configuration changes, blocking, key or credential rotation, disabling accounts;
- creating objects in any tool: tickets, cases, annotations, saved searches, dashboards;
- any acquisition that changes a host (a memory or disk capture, a session on the machine).

When proving a link would need one of these, label the link `Assumed` and put the check in `## To confirm, a human would…` in [report.md](../templates/report.md). Name the gap in [ledger.md `## Gaps`](../templates/ledger.md#gaps).

Fixes, containment and mitigations are written as prose for a human: what to change, why, and what it costs. Never a runnable command, a patch or a config fragment. The only commands a report may carry are read-only ones.

## Operator steps

For any system the agent cannot reach (a ticket system or wiki with no CLI or MCP server, a provider console, a vendor portal, a database), and for anything it will not classify, the agent writes a step the operator can follow without guessing. Each step names:

- **where:** the exact system, page or command, and the filters (time range in UTC, with the operator's local time beside it, and the identifiers to look for);
- **what to copy:** the exact fields or rows, and how much (a count, a top-N, a time bucket), kept small;
- **what to redact before pasting:** secrets, cookies, tokens, authorization values, full phone numbers, emails, names;
- **why:** one line, so the operator can refuse it knowingly.

An operator step is a row in the query log with runner `operator`. The result comes back as `operator-supplied` with the time it was received (UTC), and the pasted item gets a row in [ledger.md `## Chain of custody`](../templates/ledger.md#chain-of-custody). The paste is redacted again by the agent before anything goes into the ledger ([evidence.md `## Redaction`](evidence.md#redaction)). An operator paste not tied to a step (an alert line, console output) is redacted the same way and recorded in the ledger `## Intake`, or in `## Chain of custody` if it is stored as a file, with its receipt time.

Operator-supplied evidence has no label ceiling when the item itself shows the mechanism in the window and scope (an exported configuration, a console export). A paraphrase ("they told me it was in monitor mode") is a lead.

The run does not wait for operator steps, with one exception: an unclassifiable command when the credentials answer is "no" is a stop ([Credentials line](#credentials-line)). Otherwise it continues on the sources that answer, and the step stays open as a gap until the result arrives.

## A block is a gap

A denied call, an expired session, a missing token or an unreachable system is recorded as a gap with its effect on labels and how the operator could fill it. Do not route around it with another account, another tool or someone else's token. A re-auth step is written for the operator to run themselves and is never run by the agent.
