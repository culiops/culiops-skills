# Path trace

Read this before Phase 4. Results go in [record.md `## Path trace`](../templates/record.md#path-trace), one table per traced resource, and the findings it produces in [`## Findings`](../templates/record.md#findings).

## Sensitive classes

A change is in a sensitive class if it touches any of these. The list is the same as iac-change-execution's fresh-eyes list.

- Usage-billed resources, whose cost grows with requests: message send, paid API calls, LLM calls, egress.
- Network exposure.
- Access control (IAM, RBAC).
- Edge and WAF.
- Data stores.
- Secrets and encryption.

Each changed resource in one of these classes gets a trace. For a data store or a secret, the trace is its access path: who can reach it after this change (network, IAM, resource policy), and which consumers break if it is replaced.

## Upward trace

Trace from the changed resource or permission up to the entry point that triggers it. Read both the deployed ref and the PR head or companion PR ([reads.md `## App source`](reads.md#app-source)).

1. **Link IaC to app** by the names the IaC hands over: environment variables and config keys, ARNs, topic, queue and secret names, and the IAM role attached to the workload. Search for each name by ref.
2. **Find the call sites** of the SDK action (for example the send-message call for a new publish permission).
3. **Walk up the callers** to the route, consumer or schedule that registers them.
4. **Read the middleware chain on that route.** It includes authentication, rate or quota limits, and bot or CAPTCHA checks. Include global middleware, exclusion lists, and routes defined in IaC (an API gateway, load-balancer listener rules, an Ingress).

Rules:

- A new route reachable without authentication, in the PR head or a companion PR, is `introduced`. When it is public by design (sign-up, login, a one-time code), the finding is its missing limits, not its missing authentication.
- A grant with no caller at either ref becomes a question for the author: "which code will use this permission?". It is never cleared.
- A hop the trace cannot follow is `UNVERIFIED: <why>`, never "no caller". Static tracing misses dynamic dispatch, dependency injection and config-driven routing.
- **Bound.** Stop at the first entry point reachable from outside: the internet, another tenant or a partner. With more than 5 callers, list them all, then trace the unauthenticated ones first, up to 5. List the rest as `not traced` (a builder call; the spec leaves the number open).

## Layers

For each control layer on the path, record exactly one status. The layers depend on the path:

- **A request path** (route, consumer, schedule): edge, WAF or rate rule, bot defence, authentication, app-level limit, and alarm.
- **Usage-billed resources** add one row per provider-side cap: spend limit, quota, and country or destination rules.
- **A data store or a secret:** network reach, access control, encryption at rest, backup, and alarm.

| Status | Rule |
|---|---|
| `verified present` | Evidence shows the layer applies to this path. |
| `verified, does not cover this path` | Evidence shows the layer exists, but its scope excludes this path: a scope-down statement, a path or host match, or an unassociated resource. |
| `claimed, not verified` | Only a claim (`ticket:`, `wiki:`, `pr-desc:`, `operator-stated`, `ai:`) says it is there. |
| `not found` | The reads that would show it found nothing. Name those reads. |
| `out of reach` | No read in scope can see it, for example a third-party console. It becomes a question for the author. |

Evidence rules:

- When a claim says a layer is there and no read in scope can see it, the status is `claimed, not verified`. Use `out of reach` only when nothing claims it either. Use `not found` only when a read that could show the layer found nothing.
- Code can show an app-level limit is *missing* (`app:`), and an `app:` citation at the ref that runs can show it present.
- Code cannot show that an edge layer *covers* the path. Edge coverage (CDN, WAF, rate rule, bot defence) needs `live:`. `code:` shows what is configured; `live:` shows that it is attached and in force.
- A provider-side cap needs `live:`, or `code:` for the IaC-managed setting plus `docs:` for the provider default when the setting is absent.
- `claimed, not verified` and `out of reach` count as absent for findings and the verdict. That is the Iron Law.

## Worst-case spend

For a usage-billed resource: an attainable request rate × the unit price = spend per hour.

- **Rate:** the tightest bound evidence supports, for example a `verified present` rate rule's limit or a provider throughput quota from `live:` or `docs:`. Otherwise it is an assumption, labelled `assumption`.
- **Price:** from `docs:`, a pricing page read this session, with the date. Pick the most expensive destination or tier the path allows.
- **What bounds the total.** A per-source limit (per IP, per user, per phone number) does not bound total spend when sources rotate. Name the provider-side cap separately, and say from `docs:` whether it can be overshot before it takes effect.
- A cost diff (Infracost or similar) shows usage-billed resources at $0 by default. It is never evidence of low cost.

## Finding class

Classify each finding, then set its severity:

- **Introduced:** a risk the diff creates. It is blocking when the risk is real on evidence.
- **Activated:** a gap that already existed and that this diff newly connects to cost or exposure. It is blocking *only when* a cap is within reach of IaC and this PR adds none: an enforced spend limit, a quota, or a country block. The ask is that cap, not fixing another team's WAF. If no cap is within reach, it is `should-fix`, with the owner named as a question.
- **Pre-existing:** unchanged by this diff. It is non-blocking and listed in its own section for the owner.

How these rules apply (builder calls):

- *Within reach of IaC* means the setting is managed, or can be added, in this IaC repo with a provider it already uses.
- A path that this PR or a companion PR newly makes reachable from outside (a new public host, listener, route or ingress rule) is `introduced` when it lacks authentication or a rate limit, even if the routes behind it are old. A missing spend cap on that path is still `activated`, under the cap rule above.
- When several caps are within reach, the blocking ask is the one that bounds total spend (an enforced spend limit or quota). The other caps, and per-path layers such as a WAF rate rule, are `should-fix`.
- A layer that is `claimed, not verified` or `out of reach` becomes a finding of severity `question` for the author (does it cover this path?), never an ask to add or fix it.
- A finding whose fix sits in a companion PR names that PR in its ask (for example "blocking until #77 adds a limit").
