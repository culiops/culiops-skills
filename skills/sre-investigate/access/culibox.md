# Access inside Culibox (Atlassian slice)

verified: live (Culibox session, 2026-12-20: `agentbox-env --list`, a scoped Jira binding with a ticket read and a JQL search through the wrapper, egress refusal, an unknown entry name, environment passthrough) · docs-only (Confluence bindings)

Culibox is an optional per-session container. It holds tokens in a broker and hands each one to a single command (`agentbox-env <entry> -- <command>`), and it refuses network hosts outside the session's egress list. This file is the contract for one slice of it: static Atlassian tokens for Jira and Confluence reads. It is written so that other skills can adopt it. AWS profiles, Kubernetes contexts, MCP servers started from bindings and every other token are not in this slice: they keep the standalone rules in [standalone.md](standalone.md) (culiops-skills #38).

Standalone stays first-class. When the mode check says standalone, nothing in this file applies.

## Mode

```bash
command -v agentbox-env
[ -n "${AGENTBOX_BROKER:+x}" ] && echo "AGENTBOX_BROKER: set" || echo "AGENTBOX_BROKER: unset"
```

- **Both succeed** (a path, then `set`): Culibox mode. Print exactly this line once, in the first message:

  ```text
  Culibox detected. Jira and Confluence use Culibox token bindings; everything else runs as standalone (culiops-skills #38).
  ```

- **Anything else:** standalone. Print no mode line.

## Bindings

Run once, when the request or the trigger names a ticket or a page:

```bash
agentbox-env --list
```

The output is text written for people. Each entry starts with an unindented line `<entry> [<label>]`, followed by indented `key: value` lines. An Atlassian entry carries `provider:`, `env:` (secret names), `config:` (`NAME=value` pairs) and `hosts:`; a line may be missing, and entries of other providers use other keys. Read it; do not write a parser for it.

- **Which entry serves which app.** An entry whose `config:` line contains `JIRA_URL=` serves Jira; one whose `config:` contains `CONFLUENCE_URL=` serves Confluence. One entry may serve both. `<entry>` is the first word of the entry's first line.
- **Several entries for one app.** Use the one `tickets:` in `environment.md` names (`tickets: agentbox-env <entry>`). If it names none, ask the operator which one, and read nothing from that app until they answer.
- **No entry for an app.** Fall back to the standalone variables for that app, checked with `${VAR:+x}` in your own shell. If they are unset too, the app is a gap; fix: bind an Atlassian token for that app in Culibox.
- **Names, not values.** The ledger's Access table records the entry name and the variable names it provides (`JIRA_URL`, `JIRA_USERNAME`, `JIRA_API_TOKEN`), never a value from `config:`. The one exception is `ATLASSIAN_SITE_URL`, which may build the browse link for a human.
- **`hosts:` is not the egress list.** It names the binding's own hosts. The session may allow more or fewer; find out by calling, never by predicting.

## Calls

A token exists only inside the command `agentbox-env <entry> -- <command>` runs. Every recipe in [Tickets and wiki](../playbooks/external.md#tickets-and-wiki) keeps its path and its `curl` arguments; only the front changes, to this fixed wrapper:

```bash
agentbox-env <entry> -- sh -c 'p=$1; shift; exec curl -sS -u "$JIRA_USERNAME:$JIRA_API_TOKEN" -G "$JIRA_URL$p" "$@"' sh \
  '/rest/api/2/issue/<KEY>' \
  --data-urlencode 'fields=summary,status,resolution,resolutiondate,created,updated,labels,components,description' \
  > "$RUN/x-ticket-<KEY>.json"
```

For Confluence the script reads `$CONFLUENCE_USERNAME:$CONFLUENCE_API_TOKEN` and `$CONFLUENCE_URL$p`.

- **The script in single quotes is fixed.** Copy it as written and never put a ticket key, a query or any other value inside it: text placed there is run as shell code beside the token. The path and every `curl` argument follow `sh` as separate words, quoted exactly as in the standalone recipe, so JQL and CQL need no re-quoting.
- **Ticket keys and page IDs are checked first.** A key must match `^[A-Z][A-Z0-9_]*-[0-9]+$` and a page ID `^[0-9]+$` before it goes into a path; one that does not is not sent.
- **Everything else stays outside.** The redirect, `$RUN`, pipes and `jq` belong to your shell: a variable that is not exported does not reach the wrapped command.
- **The binding sets the URL.** Classic or scoped, the recipe is the same. Do not read a cloudId and do not call the site URL: a scoped binding's egress usually allows only `api.atlassian.com`.
- **Curl, not an MCP server.** Use these calls even when the session runs an Atlassian MCP server.

## Refusals

| What you see | Meaning | Record |
|---|---|---|
| `curl: (56) CONNECT tunnel failed, response 403`, exit 56 | the host is outside the session's egress list | gap, cause `egress refused`; fix: allow the host in the Culibox session's egress |
| `agentbox-env: <entry>: this session has no token entry named "<entry>"`, exit 1 | wrong entry name | read `agentbox-env --list` again once and use a listed name |
| 401, 403, or a 404 with `x-seraph-loginreason: AUTHENTICATED_FAILED` | the token did not log in, or lacks a scope | gap, as for a standalone token; fix: check the token's scopes in Culibox |

- **An egress refusal is a gap, never retried another way.** Not another URL, not an MCP server, not the standalone variables, not a different entry. The claims that needed the source are capped as in [Backend gaps](standalone.md#backend-gaps).
- **Never request elevation.** A skill never asks for, starts or suggests a Culibox elevation window. A refused read is a gap; the fix names what the operator could bind or allow, nothing more.
