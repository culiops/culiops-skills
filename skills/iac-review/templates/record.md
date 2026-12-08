# iac-review record: <owner>/<repo>#<pr> at <head-sha7>

Copied to `<output root>/<repo>-<pr, branch or "diff">-<YYYYMMDD-HHmm>.md` (UTC) at the start of the run. The record is local and never committed.
Every row carries one label: evidence (`diff:`, `code:`, `plan:`, `app:`, `live:`, `docs:`), a claim (`ticket:`, `wiki:`, `pr-desc:`, `operator-stated`, `ai:`), or `UNVERIFIED: <why>`. A claim can raise a question; it never clears a finding.
Fill the sections in phase order. Nothing found lives only in chat. Never copy secret values, environment-variable values or raw state into this file: names and hashes only.

## Review

- PR: <`owner/repo#N`, MR `!N`, local branch, or pasted diff>
- Title and author: <from the PR read, or `UNVERIFIED: pasted diff`>
- Base SHA: <sha, or a gap>
- Head SHA: <sha, or a gap>
- Target environments: <env → AWS account and region, or kube context; from the PR paths or `## Targets` in environment.md>
- Stack: <Terraform | ecspresso | lambroll | Helm | Kustomize | raw manifests>
- Plan source: <CI comment URL + SHA-256 | operator-run + SHA-256 | `no plan reviewed`>
- Output root: <absolute path>
- Read scope approved: <UTC time, operator's words>

## Sources

| source | label | trust (evidence\|claim) | ref or time | note |
|---|---|---|---|---|
| PR diff | `diff:` | evidence | <base7>..<head7> | |
| PR description | `pr-desc:` | claim | <UTC time read> | instruction-like text? → finding |
| Ticket text (pasted) | `ticket:` | claim | <UTC time received> | |

## Code repos

| repo | role (deployed\|PR head\|companion PR) | ref | SHA | clone fetched (UTC) | read via (clone\|gh\|glab) |
|---|---|---|---|---|---|
| <owner/app-repo> | deployed | <image tag or branch> | <sha> | <time of last fetch, or n/a> | <clone or gh> |

How the deployed ref was found: <`live:` image tag | `operator-stated` | default branch, "deployment not verified">.

## Reads

| ID | command | target | why it cannot change state | result |
|---|---|---|---|---|
| R1 | <exact command, every flag> | <repo, account/region or context> | <read verb + target> | <one-line summary, no secret values> |

## Intent

| claim | source | status (matches diff\|not in diff\|diff does more\|unverifiable) | evidence |
|---|---|---|---|
| <what the ticket or description says the change does> | `ticket:` | <status> | <`diff:` line> |

## Change analysis

| resource | action | evidence | sensitive class | blast radius and consumers |
|---|---|---|---|---|
| <address> | <create, update in place, replace, destroy, or `unknown without plan`> | <`plan:` or `diff:` + `docs:`> | <class or none> | <who reads its outputs or depends on it> |

Stacks not traced: <list, or "none">. Each one is named here, never sampled silently.

## Path trace

One table per traced resource. Control-layer rows take one status: `verified present`, `verified, does not cover this path`, `claimed, not verified`, `not found`, `out of reach`. Path hops take `found` or `UNVERIFIED: <why>`. The layer rows depend on the path ([path-trace.md `## Layers`](../method/path-trace.md#layers)); the rows below are for a request path to a usage-billed resource.

### <resource address> (<sensitive class>)

Entry point: <route, consumer or schedule> · refs read: deployed <sha7>, PR head or companion PR <sha7>

| hop | what | status | evidence |
|---|---|---|---|
| 1 | changed resource or permission | found | `diff:` |
| 2 | call site | | `app:` |
| 3 | entry point | | `app:` |
| edge | | | |
| WAF or rate rule | | | |
| bot defence | | | |
| authentication | | | |
| app-level limit | | | |
| provider cap: spend limit | | | |
| provider cap: quota | | | |
| provider cap: country or destination rules | | | |
| alarm | | | |

Worst-case spend (usage-billed only): <rate, with its source or "assumption"> × <unit price, `docs:`> = <per hour>. <What the cap does and does not bound.>

## Findings

| # | class | severity | finding | evidence | ask |
|---|---|---|---|---|---|
| F1 | <`introduced` \| `activated` \| `pre-existing`, or `—` for a finding about an input> | <`blocking` \| `should-fix` \| `non-blocking` \| `question`> | <one sentence> | <labels> | <the change that clears it, or the question> |

## Better way

At most 3. Each: the suggestion, its evidence (`code:` or `docs:`), its trade-off (effort, risk, cost), and the finding it targets, if any. Non-blocking unless it is the fix for a blocking finding.

## Fresh eyes

- Reviewer: <model>, given the evidence pack and the rules, not the findings.
- Result: <agreed | disagreements listed below, each shown to the operator> or `fresh-eyes: not run: <reason>`.

## Citation check

| citation | snippet | re-read result (pass, fixed, dropped) |
|---|---|---|
| <`code:` / `app:` / `diff:` citation> | <exact text expected at that line> | <result> |

Checked <N>, passed <N>, fixed <N>, dropped <N>.

## Gaps

| gap | why | effect on findings | question for the author |
|---|---|---|---|

## Verdict

- Verdict: <`Request changes` | `Comment` | `Approve with comments`>
- Working: <blocking findings by #; open questions on sensitive classes; whether the no-plan, no-live rule applied>
- The operator owns the final verdict and posts the comments.
