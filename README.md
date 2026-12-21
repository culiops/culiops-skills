# CuliOps

SRE, cloud-cost and infrastructure-change skills for [Claude Code](https://claude.com/claude-code), for teams on **AWS and Kubernetes**.

You ask Claude for operations work in plain words ("is this safe to apply?", "why did our AWS bill spike?", "we're taking over service X"). The matching skill starts on its own. It asks for your approval before anything that changes your systems, shows you the commands at each step that matters, and backs every finding with evidence you can check.

## Install

In any Claude Code session:

```
/plugin marketplace add culiops/culiops-skills
/plugin install culiops@culiops
```

Start a new conversation and the skills are available. Update with `/plugin marketplace update culiops`, remove with `/plugin uninstall culiops@culiops`.

You also need the CLIs for your stack (`aws`, `kubectl`, `helm`, `kustomize`, `terraform`, …). Each skill lists what it needs, including the read-only permissions, before it runs anything.

## Supported stack

| | Supported | Recognised only |
|---|---|---|
| **Cloud** | AWS, Kubernetes (EKS or any cluster) | — |
| **IaC / deploy tools** | Terraform, ecspresso, lambroll, Helm, Kustomize, raw manifests | CloudFormation, SAM, Serverless Framework, CDK, Ansible |

"Recognised only" means a skill can tell you a resource is owned by one of these tools, then says it is not supported and stops. It never improvises. GCP, Azure, Pulumi and Bicep were removed in v0.11.0; the last multi-cloud version is at tag [`archive/multi-cloud-v0.10.0`](https://github.com/culiops/culiops-skills/tree/archive/multi-cloud-v0.10.0).

## Skills

| Skill | Use it when you say… | You get | Changes anything? |
|---|---|---|---|
| [**service-discovery**](skills/service-discovery/SKILL.md) | "discover service X", "what does X use", "build a runbook for X" | A resource catalog with dependencies, naming patterns and per-alarm runbooks, from IaC code or, without IaC, from docs and diagrams checked against live state | No. Read-only |
| [**runtime-trace**](skills/runtime-trace/SKILL.md) | "runtime profile for X", "what's actually running for X" | What an AWS service really costs, who changes it, what calls it, its activity baseline and where it lives | No. Read-only, API cost capped at $1 |
| [**service-takeover**](skills/service-takeover/SKILL.md) | "we're taking over service X from team Y" | A guided takeover, ending in a readiness scorecard and a handoff package | No. Read-only |
| [**pre-flight**](skills/pre-flight/SKILL.md) | "is this safe to apply?", "pre-flight this plan" | A GREEN / YELLOW / RED risk report across 11 categories, with mitigations | No. Read-only; live checks only if you opt in |
| [**iac-review**](skills/iac-review/SKILL.md) | "review this PR", "someone asked me to review this Terraform PR", "review MR !123" | An evidence-labelled review record under `.culiops/iac-review/` and paste-ready comments: the ticket's intent checked against the diff, sensitive changes traced to their public entry point and the controls on that path, findings split into introduced, activated and pre-existing, and at most 3 better ways | No. Read-only, drafts only |
| [**iac-change-execution**](skills/iac-change-execution/SKILL.md) | "resize the database", "add an alarm", "implement this ticket" | The change made in your IaC code: research, plan, code, pre-flight, apply or PR, verify; dev / light / full lanes by plan risk; staging before prod | **Yes.** Edits code; applies only after your approval |
| [**change-comms**](skills/change-comms/SKILL.md) | "draft a heads-up", "tell the service owners" | Paste-ready heads-up, result and ticket-closing messages, with secrets redacted | No. Drafts only, never sends |
| [**cloud-cost-investigate**](skills/cloud-cost-investigate/SKILL.md) | "why did our bill spike?", "where can we save?", "what does X cost?" | A cost report (anomaly, waste or attribution) with a ranked remediation list | No. Read-only |
| [**cost-optimize-plan**](skills/cost-optimize-plan/SKILL.md) | "which of these savings are safe to act on?" | Each recommendation verified and sorted from fast win to do-not-act, with rollback notes | No. Read-only; stops at the plan |
| [**sre-investigate**](skills/sre-investigate/SKILL.md) | "why is X failing?", "why is X slow?", "investigate this alert", "RCA for this incident" | An evidence-labelled RCA report and ledger under `.culiops/sre-investigate/`: impact, recurrence, what changed, and a causal chain where every link is Confirmed, Likely or Assumed; an opt-in module can query S3 access logs (CloudFront, ALB, WAF) | No. Read-only |
| [**security-investigate**](skills/security-investigate/SKILL.md) | "someone is abusing our API", "how did they get past X", "investigate this security event" | An evidence-labelled report and local history under `.culiops/security-investigate/`: what happened, the path the activity took through each layer, and why each control did not stop it; every claim is Confirmed, Likely, Assumed or Ruled out | No. Read-only |

`iac-change-execution` also reads the health of what it changes. It checks the changed resources and their direct dependents and dependencies before each apply and after it. A change that is not app-facing (an alarm, tags, a backup schedule) gets only its own service and front door, with no metrics read after the apply; a scaling count is the exception and gets the full check. On a CI, GitOps or PR-automation path, peak traffic at merge time can't be read, so such a change is at best YELLOW. That is by design: when the busiest hours can be read, the verdict shows them, and you merge outside them (see the CHANGELOG's Behaviour to know). A regression after an apply stops the run at a hard gate, and only a reason you type continues past it. The same reads answer most of pre-flight's context questions for you, and a `Checked for you:` block shows each answer with its source. You still get one line for what the skill can't see, such as a declared incident or a change freeze, and your experience answers are remembered outside the repo.

## How they fit together

```
Take over a service
  service-takeover ──► service-discovery + runtime-trace ──► scorecard

Make a change
  iac-change-execution (runs pre-flight) ──► apply or PR ──► change-comms

Cut cost
  cloud-cost-investigate ──► cost-optimize-plan ──► iac-change-execution

Investigate an incident
  sre-investigate ──► (a human decides the fix) ──► iac-change-execution ──► change-comms
```

Cost items go to `iac-change-execution` one at a time. Each skill also runs on its own. `iac-change-execution` runs pre-flight itself. Everywhere else, the skill gives you the exact command for the next one and you run it.

## How the skills behave

- **You approve what matters.** Every skill has stop gates. Commands are shown in one batch before they run, read-only steps are kept apart from changes, and the permissions needed are listed up front.
- **Evidence, not memory.** Every finding and every decision (a score, a tier, a verdict, "safe to delete") cites where it came from: code (`path:line`), a live read-only query, a plan, or official docs read in the session. When code and live state disagree, the skill shows the drift instead of picking one.
- **Current sources first.** Cloud services and tools change faster than any model's training data. So the tool's own output for your target (`terraform plan`, `kubectl explain`, CLI help) comes first, then official docs for the version you run, then recall. Recall is marked `UNVERIFIED` and never decides anything.
- **Fails closed.** Unknown is never treated as safe. An unverified claim can't justify a delete, replace or resize, and a missing signal lowers the verdict.
- **No company assumptions.** Nothing assumes your roles, chat or ticket tool, account layout, naming, Git host, or whether CI applies on merge.

Everything a skill writes goes under `.culiops/<skill-name>/` in your repo, so it's easy to find, regenerate, or gitignore. To keep records out of your repos (personal notes, sensitive output), set `CULIOPS_HOME`: skills then write to `$CULIOPS_HOME/<owner>/<repo>/<skill-name>/` and never offer to commit. The one exception is security-investigate, which uses `$CULIOPS_HOME/security-investigate/` with no owner/repo segment, so its history is shared across repos; without `CULIOPS_HOME` it uses `.culiops/security-investigate/` per repo.

## Fewer permission prompts (optional)

A skill shows its commands before it runs them, and Claude Code can still ask again through its own permission prompt. You can keep both. If you want fewer, allowlist only the read-only commands you actually see the skills run, per service and per command (`aws ecs describe-services`, `kubectl get deployments`), never a wildcard across services such as `aws * get-*`. Claude Code's built-in `/fewer-permission-prompts` builds that list from your own sessions; review what it adds. The rule syntax is in [Claude Code's permissions documentation](https://code.claude.com/docs/en/permissions).

These commands look read-only and are not. Do not allowlist them; leave each one to its prompt:

| Command | Why it is not a plain read | Documentation |
|---|---|---|
| `terraform plan` | Terraform queries data sources while planning, and the `external` data source runs a program the configuration names. | [Data sources](https://developer.hashicorp.com/terraform/language/data-sources): "Terraform attempts to query data sources during the planning phase"; [external data source](https://registry.terraform.io/providers/hashicorp/external/latest/docs/data-sources/external): "an external program ... to act as a data source" |
| `kubectl exec`, `kubectl port-forward` | Run a command inside a container; open a local port into a pod. | [kubectl exec](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_exec/): "Execute a command in a container"; [port-forward](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_port-forward/): "Forward one or more local ports to a pod" |
| `aws ssm send-command` | Runs commands on managed nodes. | [SendCommand](https://docs.aws.amazon.com/systems-manager/latest/APIReference/API_SendCommand.html): "Runs commands on one or more managed nodes" |
| `aws secretsmanager get-secret-value`, `aws ssm get-parameter --with-decryption` | Return secret values. | [GetSecretValue](https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_GetSecretValue.html): "Retrieves the contents of the encrypted fields"; [GetParameter](https://docs.aws.amazon.com/systems-manager/latest/APIReference/API_GetParameter.html): `WithDecryption` "Return decrypted values for secure string parameters" |
| `helm diff ... --show-secrets` | Prints secret values unredacted. | [helm-diff](https://github.com/databus23/helm-diff): `--show-secrets` "do not redact secret values in the output" |
| `kubectl get secret ... -o yaml`, `-o json` | Print every secret value (base64 only encodes it). | [Secrets](https://kubernetes.io/docs/concepts/configuration/secret/): "The values for all keys in the `data` field have to be base64-encoded strings" |
| `helm get values`, `helm get manifest` | Print the release's merged values and rendered manifests, including any Secret objects. | [helm get values](https://helm.sh/docs/helm/helm_get_values/): "downloads a values file for a given release"; [helm get manifest](https://helm.sh/docs/helm/helm_get_manifest/): "fetches the generated manifest for a given release" |
| `aws lambda get-function`, `aws lambda get-function-configuration` | Return the function's environment variables, which often hold credentials. | [FunctionConfiguration](https://docs.aws.amazon.com/lambda/latest/api/API_FunctionConfiguration.html): `Environment` "The function's environment variables" |
| `aws configure export-credentials` | Prints the profile's access key, secret key and session token. | [export-credentials](https://docs.aws.amazon.com/cli/latest/reference/configure/export-credentials.html): "retrieve AWS credentials using the AWS CLI’s credential resolution process and display the credentials in the specified --format" |

## Repository layout

```
.claude-plugin/   Plugin and marketplace manifests
skills/<name>/    SKILL.md, examples/, detectors, assessors, playbooks, templates
tests/fixtures/   End-to-end fixtures each skill is checked against
CHANGELOG.md      Release history
```

## Contributing

Issues and PRs are welcome. A new skill follows the same shape as the existing ones:

- A `SKILL.md` with an Iron Law, constraints, rationalization prevention, red flags and a gated workflow.
- A `## Model Routing` table that maps each step to a model tier (`opus` for safety-critical analysis, `sonnet` for mechanical steps) with inputs, outputs and rationale. When a mistake in a step could affect safety, keep it on `opus`.
- `examples/` with read-only CLI templates and least-privilege guidance, for AWS and Kubernetes alike.
- At least one end-to-end fixture under `tests/fixtures/` with a `DRY-RUN-NOTES.md`.

The skill designs draw on SRE and infrastructure books (the Google SRE books, *Infrastructure as Code*, *The Phoenix Project* and others).

## License

MIT. See [LICENSE](LICENSE).
