# Access inside Culibox (shared by every culiops skill)

verified: live (Culibox session, 2026-12-20: `agentbox-env --help` and `--list`, `aws sts get-caller-identity --profile <connection>`, the bare-profile refusal, `aws configure export-credentials`, an egress refusal, a wrapped Jira read, a Cost Explorer read denied to the write role during a write window) · docs-only (two or more connections, `s3_read`, MCP servers started from token entries, write-window timing)

Culibox is an optional per-session container. It mints short-lived AWS credentials per named connection, hands each static token to one command at a time, can start MCP servers from token entries, and refuses network hosts outside the session's egress list. A skill that links here reads this file before its first cloud, cluster or token call. Its own rules (gates, identity checks, evidence labels, gaps) still apply; this file only says how access works in a box.

Standalone stays first-class. When the mode check says standalone, nothing in this file applies and the skill never mentions Culibox.

## Mode

```bash
command -v agentbox-env
[ -n "${AGENTBOX_BROKER:+x}" ] && echo "AGENTBOX_BROKER: set" || echo "AGENTBOX_BROKER: unset"
```

- **Both succeed** (a path, then `set`): Culibox mode. Print this line once, in the first message:

  ```text
  Culibox detected: AWS through connection profiles, tokens through agentbox-env, no elevation requests.
  ```

- **Anything else:** standalone. Print no mode line.

## Bindings

Run once per run, before the first cloud, cluster or token call:

```bash
agentbox-env --list
```

The mode check and `--list` are local reads (the box's own files and broker, no cloud call): like `command -v`, they need no gate or approval.

The output is text written for people, in sections: `AWS connections`, `GitHub`, then one block per token entry. A block starts with an unindented line `<name> [<label>]` (an AWS connection adds marks such as `[write-capable]` and `[write window open]`), followed by indented lines. There is no machine-readable form: read it, do not write a parser for it.

- **AWS connection:** `account … · role … · region …`, a `base role:` line, a `write window:` line, and `use: aws --profile <name> …`. `<name>` is the AWS profile name inside the box.
- **GitHub:** the owner, `repos:` and `permissions:`. `git` and `gh` work as usual for the listed repos only.
- **Token entry:** `provider:`, `env:` (secret names), `config:` (`NAME=value` pairs) and `hosts:`. A line may be missing.
- **Names, not values.** Records keep connection names, entry names and variable names, never a value from `config:`. Account IDs and role names may be recorded where the skill already records them.
- **`hosts:` is not the egress list.** The session may allow more or fewer hosts; find out by calling, never by predicting.

## AWS

Every AWS command in a box names its connection: `aws … --profile <connection>`. Never rely on a default profile: with two or more connections bound there is none, and `--profile default` is refused even when one connection is bound.

**Which connection.** The skill's own text names a profile (from `environment.md`, the operator, a catalog or a plan target). Map it once and say the mapping in the next message:

1. A connection with the same name → use it.
2. Else the connections whose `account` equals the account the skill expects: exactly one → use it; several → ask which, and run nothing against that account until the operator answers.
3. The skill does not know the account yet: one connection bound → use it; several → ask which, listing each name, label and PROD mark. Never pick silently.
4. No connection for the account → that account is a gap; fix: bind a connection for it in Culibox.

The skill's identity check then runs as written, through the mapped connection (`aws sts get-caller-identity --profile <connection>`). A mismatch is the skill's own mismatch stop.

- **Region.** `AWS_REGION` is set only when every bound connection shares one region. Pass `--region` on every regional command.
- **Terraform and other SDK tools** read the connection through `AWS_PROFILE=<connection>` set for that one command. A provider block that pins a profile that is not a connection, or an `assume_role` the connection's role cannot assume, means the plan cannot run in this box: say so and use the skill's by-hand path. Never edit IaC code to make a box work.
- **Tools that cannot read `credential_process`** (s5cmd, for one) get keys from `aws configure export-credentials --profile <connection>` for that one command or batch. The keys last about 15 minutes; never print them or write them to a file: load them in the same command that runs the tool.
- **S3 object reads** may be limited to the connection's `s3_read` list. An `AccessDenied` on an object read is a gap with cause `outside the connection's S3 read scope`, never retried with another connection.
- **Expired sign-in.** The fix is a sign-in on the Culibox host, for that connection's source. Never run `aws sso login` in the box; where the skill writes `! aws sso login --profile <profile>` as the fix, write `sign in to the source of connection <connection> on the Culibox host` instead.

## Kubernetes

Culibox has no Kubernetes connection kind. Read `kubectl config get-contexts -o name` (a local read). No context → the Kubernetes part is a gap; fix: run that part outside the box. A context that exists is used as in standalone; an exec credential that calls `aws` works only through a connection, and a refusal from it is a gap. Never write a kubeconfig (`aws eks update-kubeconfig` included).

## Static tokens

A token exists only inside the command `agentbox-env <entry> -- <command>` runs. The command gets no shell, so a recipe that reads `$VAR` keeps its arguments and gets a fixed front:

```bash
agentbox-env <entry> -- sh -c '<fixed part of the recipe, reading $VAR>' sh <arg> <arg>
```

- **The quoted script is fixed.** Never put a key, a query or any other value inside it: text placed there runs as shell code beside the token. Values follow `sh` as separate words, quoted as in the standalone recipe.
- **Redirects, pipes and `jq` stay outside**, in your own shell.
- **Which entry.** Pick it by `provider:`, `env:` and `config:`. Several entries for one service: use the one `environment.md` names (`agentbox-env <entry>`), else ask. One command never names two entries.
- **No entry.** Fall back to the standalone variables, checked with `${VAR:+x}`. Unset too → gap; fix: bind a token for that service in Culibox.
- A skill that has its own fixed scripts for a service uses them; they win over this section.

## MCP servers

A token entry can add an MCP server to the session, started through `agentbox-env`. Its name is `<entry>`, or `<entry>-<token>` when the project ticks several tokens (`sentry-prod`, `sentry-staging`); its tools appear as `mcp__<server>__*`. The session's start note lists the servers and marks the PROD ones.

- Use an MCP server only where the skill already reads through MCP servers. Name the server, and its PROD mark, in the record.
- A server the start note lists as left out, or one that fails to start, is a gap.
- One route per source: an MCP server is never the fallback for a refused call, and a call is never the fallback for a refused MCP tool.

## Refusals

| What you see | Meaning | Record |
|---|---|---|
| `curl: (56) CONNECT tunnel failed, response 403`, exit 56, or a proxy or connect error naming an AWS endpoint | the host is outside the session's egress list | gap, cause `egress refused`; fix: allow the host in the Culibox session's egress |
| `agentbox: several AWS connections are bound — pick one with --profile <name> …` | no `--profile`, or `--profile default` | add `--profile <connection>` and run it once more; this is not a gap |
| `agentbox-env: <entry>: this session has no token entry named "<entry>"`, exit 1 | wrong entry name | read `agentbox-env --list` once more and use a listed name |
| `AccessDenied` naming the connection's write role, while `--list` shows the write window open | the write role does not carry every read of the base role | gap, cause `denied to the write role during the write window`; fix: run the read once new credentials use the base role (the time `--list` gives) |
| `AccessDenied`, 401 or 403 | the role or token lacks the permission | gap, as in standalone |

- **An egress refusal is a gap, never retried another way.** Not another URL, endpoint, region, tool, MCP server, connection or entry.

## Writes and elevation

- **Never request elevation.** A skill never asks for, starts or suggests a Culibox write window. It reads the window's state from `agentbox-env --list` and quotes it; nothing more.
- **A read-only skill** whose connection shows `[write window open]` treats its credentials as write-capable while new credentials use the write role, under its own write-capable rule.
- **A skill that applies a change** quotes the connection's `write window:` line beside every apply it shows for approval. No window, or a window whose write role ends before the apply can finish → the apply would be refused: say so and offer the skill's by-hand path.
- **A refused write** (`AccessDenied`, an explicit deny) is a stop: quote it and run nothing further. Never change the change, its tags or its target to get past the write role's policy.
