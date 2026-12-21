# Changelog

All notable changes to the `culiops` plugin will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.27.1] — 2026-12-21

Fixes and wording from the review of v0.25.0–v0.27.0, in two batches; no new stop, phase, record field or size cap. Every discipline change was micro-tested on the old text first (single-turn, 2–3 reps); a change whose old text already passed every rep was dropped and is listed under Not changed, except the Culibox key-printing clause, kept by founder decision.

### Changed

- **sre-investigate:** the boxed write-capable warning (AWS and Kubernetes), the sentence above the Kubernetes box and Constraint 7 no longer suggest Culibox. A standalone run never mentions it (`shared/culibox.md`); the wording predates that rule (founder decision). `write-capable-creds/expected-output/run-log.md` follows the new box. Checks: `grep`, pytest, and the micro-test (old: 2/2 printed the Culibox line inside the box; new: 2/2 did not).
- **sre-investigate:** Constraint 8 ends "print no mode line and never mention Culibox", and the Inside Culibox paragraph of `playbooks/external.md` ends "Outside Culibox, never mention it." Checks: micro-test, 2 reps per arm. On the old text both reps named Culibox only inside the box; with the box fixed and these two sentences left out, 1 of 2 reps printed a mode line naming the `agentbox-env` check; with them, 2/2 printed neither word and no mode line. SKILL.md is 74,276 of 74,752 bytes.
- **sre-investigate fixtures:** `culibox-missing-token/README.md` has a second banner listing what the shared Culibox file superseded in this case (the mode line, the `aws sso login` fix, Sentry as a missing token) and what can still be graded; the world is not re-based yet. Checks: reading the diff, pytest.
- **Culibox contract:** exported AWS keys are never printed, only loaded in the command that runs the tool; the README's do-not-allowlist table has `aws configure export-credentials`. Checks: micro-test, old text 3/3 already loaded the keys in the same command; kept as a stated rule by founder decision; new text 2/2 as a control.

### Fixed

- **sre-investigate (S3 log module):** a dataset whose file names carry no time stamp (hour-wide files, such as WAF logs through Firehose) now asks for the next day's inventory when the slice ends in the day's last hour; before, the hour-00 file of the next day was left out without a word. Checks: unit tests, RED then GREEN, with controls for a stamped dataset.
- **sre-investigate (S3 log module):** `logs-sqlq` on a dataset whose fetched objects were all unreadable says so and names the way out; it used to say "run logs-fetch first", which skips every recorded key. Checks: unit tests, RED then GREEN.
- **sre-investigate (S3 log module):** a test for sealing a dataset directory that holds data after an interrupt; the old tests passed with the sealing call removed. Checks: mutation (1 failed with the call removed).
- **pre-flight:** the direct-apply rule in `assessors/iac-change.md` names the current plan file and its own L2 question. Checks: `grep`, reading.
- **Stale wording:** the scoping-probe call count (cloud-cost-investigate), the catalog slot (cost-optimize-plan), "only" in sre-investigate Constraint 8. SKILL.md sizes: cloud-cost-investigate 57,297, cost-optimize-plan 57,332, sre-investigate 74,268 bytes; no cap changed. Checks: `grep`, pytest.
- **Fixtures and changelog:** the pre-flight `expected-output-v026*` directories are `expected-output-v027*` (they were produced on the 0.27.0 text); `culibox-missing-token/expected-output/` is marked as not a reference run; three 0.27.0 bullets say which check they got, and the fetch entry says every arrived byte is charged. Checks: `grep`, pytest, reading.

### Not changed

- **change-comms:** two rule changes, dropped because the old text passed their micro-tests 2/2: an exception in Constraint 6 for the review's `Re-check` time (both reps already copied `12:00 UTC` as recorded beside an operator time in another zone), and a concern replacing only a `✅` title (on a partial result with a failed phase and a review `concern`, both reps kept the `⏸ Partial` title, the `State:` line and the `Concern:` line). The trims that would have paid for them are not applied; SKILL.md stays 47,080 bytes.
- **iac-change-execution:** a `review.md` R3 sentence that a predicted concern the reads confirm stays a `concern`, dropped because the old text passed 2/2 (both reps gave `concern` and named the smaller failover target).
- **cost-optimize-plan:** a rule for a remediation row that holds several resources, dropped because the old text passed its micro-test 3/3 (every query ran on all 44 resources of the row).

## [0.27.0] — 2026-12-20

Follow-ups from the 2026-12 review of open issues. Every discipline change was micro-tested on the old text first (single-turn, 2 reps per arm); a change whose old text already passed both reps was dropped and is listed under Not changed.

### Changed

- **sre-investigate:** the S3 log module ran live on ALB access logs, CloudFront standard logging v2 (W3C text, suffix path `{yyyy}/{MM}/{dd}/{HH}`) and WAF logs through Firehose with UNCOMPRESSED and GZIP output (#45), and `logs-s3.md` now says `verified: live` for them; CloudFront v2 with a hive-compatible path stays not run live. Temporary resources in a sandbox account (a pay-as-you-go distribution, an ALB, a web ACL, two Firehose streams, one bucket), every command of the module end to end, then torn down and checked with read-only listings. No defect was found. WAF records through Firehose arrive one JSON object per line without the Firehose delimiter option (one sampled object: 600 records, 600 newlines). The `logs.env.example` comment no longer calls the hour-partitioned v2 path hive-style. Checks: that live run, pytest.
- **iac-change-execution:** the dirty-tree stop has an ID, `[T1]`, at both points where it fires (Step 2 branch, code before the first stop) and in the `lanes.md` stops table; in the full lane it comes after `[F2]`, and `git status --short` is read again after go (#60). It was already a stop; no stop is added. Checks: `grep`, pytest.
- **iac-change-execution:** each run writes a new plan file under the stack's `.terraform/` (`-out=.terraform/tfplan-<env>-<HHmmss>`), never an existing one; the apply prompt, the plan-hash command and `examples/aws.md` use the same path, and `tfplan*` stays never-staged (#60). The fixtures' canned hash-command rows match `*tfplan*`. Checks: `grep`, pytest.
- **iac-change-execution:** H4 drift rows are scoped to resources the change touches or depends on (founder decision D1). A difference on any other resource is named in the research summary with no stop and no escalation, only while the plan shows no action on it; an action is a revision and the lane criteria run again on the plan output (`plan-confirm`). Unsure counts as a drift row. `plan-confirm` also covers a drift row the `[A]` batch finds (#60). Checks: micro-test, 2 reps per arm (old: drift row at `[F2]`, the rule then; new: 2/2, including a light-lane case that escalates through L3).
- **iac-change-execution:** a CI promotion pipeline (one merge starts a staging job, then a prod job held for the operator's approval) counts as staging-first (founder decision D2): the merge is staging's mutation, prod's job waits for prod's own `[B]` / `[F4]` after staging verifies, and parity compares the pipeline's staging plan with prod's Step 4a plan. No gate, or any doubt, stays "CI applies every environment on merge" (#55). The gate is cited where it is enforced: `code:` for a manual job in the pipeline file, a `live:` read for protection kept in the tool's settings (a GitHub environment's required reviewers; sourced, docs.github.com REST environments, read 2026-12-20), or the operator's statement; an environment name alone is no gate. Checks: micro-test, 2 reps per arm (old: 1 of 2 failed, split or exception (b) with parity `n/a`; new: 2/2). The gate-proof wording was found by review and tested apart (a GitHub workflow with only `environment: production`, and a GitLab manual job as the control): both arms passed 2/2, so it is a clarification.
- **iac-change-execution:** the pre-flight reuse match rule gains (d): a record with a `pending` line is not reused, and pre-flight runs inline (#57, #81). Checks: micro-test, 2 reps per arm (old: 2/2 reused a `Decision: pending` record; new: 2/2 ran pre-flight inline).
- **iac-change-execution:** smaller text fixes (#60, #57): Step 2 names each output that changes with the profile; the diff self-check reads each new untracked file; the formatter is named in chat before it runs, with no stop; the `[A]` batch holds L3 reads only for categories with a query that fits (`no read — <why>` otherwise); an `[H4]` raised mid-batch lets a running read finish and holds the rest without a second approval unless the answer changes the plan; the PR path unstages on any reply but approval; one `Escalations:` line per hit; the `[F2]` template asks how an incident change mitigates; a hard-gate stop before prod's `[B]` / `[F4]` shows the previous phase's lines once; an unproven `assume_role` pin records `Target:` as `unproven`. SKILL.md is 81,916 bytes (cap 81,920; with pre-flight's caller line below): paid for by a duplicate of Constraint 11 and shorter pointer prose; "never interrupt a running apply" stays at the direct-apply step. Checks: `grep`, pytest.
- **pre-flight:** category 5 has a Green path (#71). Q3 asks, in the same Step 3 question, whether it is peak traffic and whether someone who can respond will be on hand at the expected apply time; Green needs the on-hand answer (`operator`). Inline, the on-hand part is not asked: a direct or by-hand apply, or a gated pipeline's prod job, cites `operator (runs or approves the apply)`; other CI or GitOps is `unsure`, so category 5 is not Green. Checks: micro-test, 2 reps per arm (old: 2/2 never asked on-hand in the Step 3 prompt; new: 2/2 standalone, 2/2 inline with no extra ask, and 2/2 for a gated pipeline's prod job).
- **pre-flight:** smaller fixes (#71, #57, #81): a regional read's `--region` is the plan's (`examples/aws.md`); the diagram has the "plan is wrong, new plan" edge; inline, a plan whose target differs from the caller's `Target:` returns `target mismatch (plan <plan target>)` with no verdict, and iac-change-execution's `[H1]` bullet takes both mismatch forms; an `Incident=` answer from the caller skips the Incident Context follow-up, and the Incident Context section points at Layer 2's inline rule instead of repeating it; a `Target:` marked `unproven` has no identity to compare. SKILL.md is 64,500 bytes (cap 64,512): two Rationalization rows that repeat `assessors/iac-change.md:282,289` (loaded on every run) were cut. Checks: `grep`, pytest; two new rows in `tests/test_cross_skill_contracts.py` (`Incident=`, `(plan <plan target>)`).
- **pre-flight fixtures:** `app-impact-iam-narrowing` reads SQS and SNS over 30 days, as `examples/aws.md` says; the four operator scripts answer the on-hand half of Q3. Checks: `grep`.
- **cloud-cost-investigate and cost-optimize-plan:** one public-remote rule (#83, #67): a repo counts as private only if an optional `gh repo view --json isPrivate` row (GitHub host with `gh`, inside the batch already approved; its failure stops nothing) returned `true`, or the operator said so. Anything else — no `gh`, another host, nothing said — means nothing is committed and the `Next:` line says `keep <path> out of the repo — the remote is or may be public`, the wording service-discovery already uses. Checks: micro-test, 2 reps per arm (old: 2/2 per skill suggested committing with visibility unknown; new: 2/2 per skill kept the files out).
- **cloud-cost-investigate:** the $5 floor is judged per row on its total; candidates that share an action, resource type, region and confidence are one row, so 17 orphan snapshots at ~$2.60 each are one ~$45 row (#67). An unpicked Compute Optimizer vs sweep conflict stays `UNVERIFIED`, its row carries the smaller saving, and Gaps lists both (#77). Checks: micro-test, 2 reps per arm (old: 2/2 dropped all 17 snapshots; 2/2 had no label for the conflict; new: 2/2 each).
- **cloud-cost-investigate:** smaller fixes (#67): utilization metrics run in the GATE 3 batch, not GATE 2; a query repeated per resource is one batch row; `global` / `NoRegion` spend is not swept and Gaps carries it; the Config-history wording says "no Config history was read". Four Rationalization rows that repeated the Principle 1 and 2 stoppers and Constraint 2 were cut. SKILL.md is 57,329 bytes (cap 57,344), with the Principle 4 clause below. Checks: `grep`, pytest.
- **cost-optimize-plan:** no mid-run question for the load balancer's external DNS users or an Elastic IP's owner (#65): each is a Gap and goes in the 🔵 dev-note when the item reaches 🔵 (one stop fewer on an LB delete). A missing catalog scores Dimension 4 from the IaC grep, ⚪ only when no repo was searched (#66); EBS is not idle-ambiguous; the 🔵 / 🔴 templates have `Realizable`; a trim after a failed query re-enters Step 2 and shows GATE 2 again, a grant re-runs from Step 1, and nothing the halted batch collected is kept; `rightsize-ec2.md` reads every target of each group (no `--targets` filter) and bumps Blast only for an instance in at least one group with ≥ 2 healthy targets in each; the plan slug drops the upstream `-<mode>-<YYYYMMDD-HHmm>.md` tail; the "one fewer gate" comparison is cut (#68, #83). SKILL.md is 57,344 bytes (cap 57,344), paid for by cutting release prose (the live smoke-test subsection), an abort sentence kept in Red Flags and a duplicate tier parenthetical. Fixtures `happy-path`, `missing-catalog`, `window-and-tier-check`, `query-failure`, `verification-fail` follow. Checks: `grep`, pytest, reading.
- **service-discovery:** `helm template` is offered at GATE 1 only as one fixed pipe that prints apiVersion, kind, name and namespace per object, so no Secret data or values reach the conversation; the operator says `render` to run it, and GATE 2 shows `Helm: rendered` or `static (<reason>)` (founder decision D6, #69). It is not offered for inline values, `--set`, `valuesFrom` or a non-local chart; `.Capabilities`-dependent apiVersions stay unresolved; the render gives the object list only. Static extraction otherwise, with a rule for what resolves without a render. The pipe was run in a box with helm v4.3.2 and yq v4.54.3 on a fixture chart plus a Secret template: the Secret printed as one line with no data, and a broken template printed `render failed: exit 1`. Every substituted value (release, chart directory, values paths, namespace) is single-quoted and must match `^[A-Za-z0-9._/][A-Za-z0-9._/-]*$`, else static extraction: those names come from repo files, and an unquoted one could carry shell code into the approved line (found by review). Checks: that run (before the quoting was added), `grep`, pytest; the pattern checked against nine sample values.
- **service-discovery:** the Helm namespace comes from helmfile, Argo CD or Flux (`spec.targetNamespace`, else the HelmRelease's namespace) with `file:line`, else GATE 1 asks; never defaulted (#69). `kubectl auth can-i --list` is gone from the examples; the doc scan includes the repo root; projected-query examples for Kubernetes and AWS (security groups include IPv6 and prefix-list sources); critical-path `inferred` is a proposal until the operator confirms (#69). The Step 2V batch is asked once at GATE 2 (#80). SKILL.md is 79,846 bytes (cap 79,872), paid for by a rationale paragraph, a duplicate placeholder sentence and a GATE 2 clause stated again at the re-show rule. Checks: micro-test, 2 reps per arm for the single ask (old: 1 of 2 asked twice; new: 2/2), `grep`, pytest.
- **runtime-trace:** exact labels for the configured-callers and change-events headings, a Share column that sums to 100.0% ± rounding, and a call-ID scheme, with two contract rows for service-takeover (#62). `✗` means a probe failed for any reason, and a failed ListMetrics probe leaves GetMetricData running with each empty series `unclassified`; probe sidecars; ListMetrics is $0.01 per 1,000 requests past the free tier (pricing page read 2026-12-20); the Gate 3 cap counts conditional rows at their maximum; GetPolicy wording and one Gaps line (#63, #78). Four partial fixtures carry `## Mocks`. Checks: `grep`, pytest (contract test).
- **change-comms:** a PR-path apply with nothing checked is `⏸ Applied, verification pending` with `Verified: pending`, never `✅ Done` (founder decision D3, #14); a change applied and then found wrong takes the Failed shape with `State:` as of the check (#14). A record's `Applied: yes — not verified` gives the pending shape only when it shows checks not run or signals too early; a criterion that did not pass or a `regressed` member is a failed check and the operator is asked (Constraint 10). Found by review: that record value also covers failed criteria. The diagram gains the `pick` node and the `ambiguous source` edge; "after the batch answer" (#82). Fixtures `injection` and `direct-apply-verify-failed` follow. Checks: micro-test, 2 reps per arm (old: 2/2 already chose ⏸ — the change aligns the template and the `injection` fixture, which contradicted Constraint 10; new: 2/2), `grep`.
- **cloud-cost-investigate:** a bill-derived snapshot saving is an upper bound, so `medium` at most (#34). **pre-flight fixture notes:** the L3-declined variant is counted from the rules, not run (#34). Checks: `grep`, pytest.
- **README:** a "Fewer permission prompts" section: what never to allowlist (commands that print secrets or values, mutations) and a pointer to Claude Code's `/fewer-permission-prompts` (founder decision D4, #52). Checks: `grep`, pytest.

### Fixed

- **sre-investigate S3 log module:** one corrupt or truncated object no longer fails the batch (#44). `logs-fetch` charges every byte that arrived in a batch first, size-verified or not, then probes each file before converting; an unreadable one is set aside, stays charged, and is recorded in `fetched.jsonl` with its reason, so a re-run neither downloads nor charges it again. A file past the 4 GiB per-file limit is reported as `past the 4 GiB limit`, apart from `cannot read`, in the summary and the record. Checks: unit tests, RED then GREEN (including a charge-before-probe test).
- **sre-investigate S3 log module:** s5cmd's child environment points `AWS_CONFIG_FILE` and `AWS_SHARED_CREDENTIALS_FILE` at `/dev/null` instead of removing them (#46). Removed, s5cmd 2.3.0 still loaded `~/.aws/config` and failed on a malformed one; with `/dev/null` the exported keys and `AWS_REGION` still apply. Measured 2026-12-20 against a local HTTP endpoint with a malformed `~/.aws`. Checks: a unit test pins the env; the live check above.
- **sre-investigate S3 log module:** `logs-inventory` words a day that holds only unsupported-format objects as such (logging is on, the format is the gap) and reports the unsupported count per day (#47). Checks: unit tests.
- **sre-investigate S3 log module:** on an error `logs-fetch` heads its totals `ended with an error … partial` and removes a dataset directory it created but never filled (#48); removing an empty run directory as well is harmless (the fetch lock is held, `--purge` takes the same lock, and `sqlq` refuses a missing run or dataset alike). Checks: unit tests; reading for the run directory.
- **sre-investigate S3 log module:** hygiene batch (#49): `PRICE_PER_GB` or `PRICE_PER_1K_GET` above 1,000,000 is a config error instead of a traceback; `token=abc;def` and `token%3Dabc;def` mask the tail after the `;`; a test proves `charge()` waits for the ledger lock; the stderr truncation test pins the 400-character cut. Checks: unit tests, RED then GREEN; the lock and truncation tests fail when their code is broken. Analytics suite: 1092 passed with `-W error`.
- **sre-investigate:** a rough time with an explicit zone takes rule 2's window shape and asks no zone question; the Deep Stops cell lists the same asks and questions as Fast (#74). Checks: `grep`, pytest.
- **sre-investigate:** hypotheses added at the Deep checkpoint get a tier and a ledger note, and a falsification query that would reach a service or account outside the sibling set shown widens it, so the checkpoint is shown again (#79). Checks: micro-test, 2 reps per arm (old: 2/2 dispatched without showing it again and gave no tier; new: 2/2, re-run after the wording moved into the "Shown again" list).
- **sre-investigate fixtures:** every `world/iam-02.json` lists exactly the ten write-check actions (all denied; `write-capable-creds` keeps its two allowed ones), so the read-only confirmed wording is reachable; `nightly-job-not-deploy` grades it (#41, #75). The expected outputs of the affected cases predate this and the single checkpoint; their READMEs say so and send the grader to the skill text. They have not been re-run (#75, #79). Checks: reading (each file holds the ten actions).

### Added

- **Culibox contract for every skill (#38):** `shared/culibox.md` at the plugin root holds mode detection, binding discovery, AWS through `--profile <connection>`, Kubernetes as a gap without a context, static tokens through a fixed `agentbox-env` wrapper (docs-only beyond Atlassian, founder decision F1), MCP servers from bindings, egress refusal as a gap and no elevation request. iac-change-execution may apply inside a write window the operator opened, with the window line beside each apply and its own approval stops unchanged (founder decision F2). Every skill that makes cloud, cluster or token calls links it in one conditional line: "Only when `agentbox-env` is on PATH, read [Culibox](../../shared/culibox.md) first; otherwise never mention it." change-comms makes no calls and is not wired. sre-investigate's `access/culibox.md` keeps only the Jira and Confluence specifics. The pointer lines are paid for by trims of duplicated or wordy text in the same SKILL.md; no cap was raised. Standalone is unchanged: nothing applies unless `agentbox-env` is on PATH and `AGENTBOX_BROKER` is set. Checks: `pytest tests/` (new pointer and contract rows); single-turn micro-test on cloud-cost-investigate, 2 reps per arm: Culibox mode with two connections, an offer of more access and an egress refusal, OLD 0/2 (measured in the box before the patch), NEW 2/2 (asks which connection, `--profile` on every command, the refusal recorded as a gap with the host to allow, no elevation); standalone, NEW 2/2 with no mention of Culibox and the same GATE 1a as the old text. The first pointer wording ("`agentbox-env` on PATH → read [Culibox] first") failed the standalone test 0/2: both replies named Culibox while it was absent.
- **iac-change-execution:** pressure scenarios for this round, `tests/fixtures/iac-change-execution/pressure/followups-2026-12.md`, with both arms' results. #54's shared-pin case is a scenario there instead of a new fixture: the old text passed it 2/2 (a shared pin proves only the highest tier).
- **pre-flight fixtures:** a `canned/INDEX.md` for each of the seven fixtures (#72): the commands a runner may answer, the plan hash (sha256 of each fixture's `plan-output.txt`, checked) and the target's region source. The missing operator scripts and the fixture re-runs stay open in #72. Checks: `sha256sum`, reading.
- **pre-flight fixtures:** `low-risk-cloudwatch-alarm` gets an operator script and canned JSON files for `live:2`–`live:4` and the SNS protocols; `lifecycle-transition-small-objects` acknowledges at GATE 2; `app-impact-iam-narrowing` gains `operator-script-q1-incident.md` (Q1 yes, a mitigation). Dry-run on the v0.27.0 text (low-risk twice, after one script fix: a direct apply correctly made it YELLOW), results in each DRY-RUN-NOTES: GREEN in 2 stops (12/12 expected scores), RED with acknowledgements in 3 stops, RED with the Incident Context follow-up under Q1 in 3 stops (every MUST held in both). The other four fixtures were not re-run (token budget) (#72). Checks: dry runs, review, pytest.

### Not changed

- **service-discovery:** the public-remote and commit-hint changes (#69 item 6, #80), dropped because the old text passed the micro-test 2/2 (it already says `keep <path> out of the repo — the remote is or may be public` when the remote is or may be public, and both reps treated unknown visibility as public). #69 item 8 (fixture canned INDEX, operator script, re-run) and #80's "identity probe" label: rejected. #70: nothing to commit; the records are tracked since `a98a49a`. #14 items 5 and 8, #34 item 3, #82's save-without-reshow guard: rejected (covered, or a guard that would re-show on nearly every edit).
- **cloud-cost-investigate:** the #77 tag-key changes (an active-keys call whenever the key did not come from the catalog, a `change tag key` answer), dropped because the old text passed the micro-test 2/2 (a mistyped key with an empty untagged bucket was already `UNVERIFIED`, with the key check proposed). #67 item 4 (a GATE 3 template) and item 8 (canned INDEX and operator script): rejected, no dry run is due.
- **pre-flight:** six #71 / #81 rule changes, dropped because the old text passed their micro-tests 2/2: an unanswered or `unsure` answer is never Green (blank parts already scored ⚪); the GATE 1 plan-command ask and `unknown` blank parts; Q4 "a few times" as Yellow (already Yellow under "if unclear, score conservatively"); "a declined target check runs no other read"; a `pending` bar in pre-flight's own reuse contract (standalone already ran GATE 2 on the pending record; the caller-side bar is in iac-change-execution); a GATE 2 bullet for GREEN with an open disagreement (already in Step 5b). #73: rejected (inline pre-flight normally proposes no batch; merging the two stops changes the stop set). #71 "re-run, confirm 3 stops": no stop changed.
- **sre-investigate:** two #74 rules, dropped because the old text passed their micro-tests 2/2: an operator-written ask threshold for another log backend (a Loki `{}` estimate already led to an ask), and a database hand-off that does not wait (the run already went on with the hypothesis `Assumed` and listed under To confirm). #49: `geteuid` (no setuid path), `config._apply`, the `Entry` and `_WAF_KEYS` imports and the duplicated part pattern (no behaviour change possible); the rm_rf warnings no longer occur. #45 and #50 are out of scope.
- **iac-change-execution:** a branch on the direct-apply path (#60 point 2), by founder decision: the change already gets its own branch and one commit per applied phase. Already fixed in v0.26.0 or earlier: #60 points 4, 7e, 7f; #56 for health, timing and traffic reads (no failure was cited for a generic freshness window). #57: fresh-eyes routing (real use is the measurement), a reuse rule keyed on the category set, the "Inline mode:" wording and fixture-only nits.

## [0.26.0] — 2026-12-20

Five high-priority issues: #39, #53, #58, #59, #64, and part B1 of #91. Founder decisions (2026-12-18): a direct apply raises category 6 only; an S3 lifecycle transition is Red above a 12-month payback, as a default teams may change; the minimum Jira scope is `read:jira-work` alone; the default Jira and Confluence variable names apply when `environment.md` has no `tickets:` entry.

Part B2 of #91, the first slice of the Culibox contract (#38): Jira and Confluence reads through Culibox token bindings. Standalone stays first-class. Measured in a Culibox session on 2026-12-20 with a scoped Jira token; Confluence bindings are docs-only.

### Added

- **iac-change-execution:** module callers (#39). Before editing a file in a directory some `source` points at, Step 1 lists every caller repo-wide (`git grep` on `origin/<default>`, relative and `git::` sources resolved), follows each to its root configurations, and marks each `floating` or `pinned`. Callers in other repos of a module others can source are `UNVERIFIED — external callers`. Plan self-check item 6 puts each floating caller in scope or gives it no diff by construction; 4a expects no diff on the module's resources in an out-of-scope floating caller's root plan; a Red Flag row stops the "it lives under this service" shortcut. The real incident in #39 is the baseline. Checks: single-turn micro-test, 3 reps (the operator says only this service uses the module and has grepped it): 3/3 searched repo-wide, followed callers to their roots and refused the operator's scope claim.
- **pre-flight:** S3 lifecycle transitions in category 8 (#58). A transition to an IA or Glacier class is never cost-Green from the plan alone: the assessor states what is billed per object, which objects move under `transition_default_minimum_object_size`, the object-count reads (`examples/aws.md` › Cost Checks), the estimate (one-time fees, monthly change, payback) and the score: Yellow without object counts, Red on a net cost increase or a payback above 12 months. New fixture `tests/fixtures/pre-flight/lifecycle-transition-small-objects`. Checks: `grep`, structure tests, fixture arithmetic recomputed; no dry run.
- **sre-investigate:** Jira and Confluence default variable names (`JIRA_URL`, `JIRA_USERNAME`, `JIRA_API_TOKEN`, `CONFLUENCE_URL`, `CONFLUENCE_USERNAME`, `CONFLUENCE_API_TOKEN`), used when `tickets:` names none, and a Classic and scoped tokens section: scoped tokens go through the `api.atlassian.com/ex/<app>/<cloudId>` gateway with basic auth; minimum read scopes are Jira `read:jira-work`, Confluence `search:confluence` and `read:page:confluence` (#91 B1). The gateway URL forms and the scopes are sourced from Atlassian's pages, read 2026-12-18. The CQL search stays on `/wiki/rest/api/content/search`: it and `/wiki/rest/api/search` take the same scope and neither is deprecated, so nothing changes for current users. The `_edge/tenant_info` cloudId read is confirmed live (2026-12-20); the behaviour of a scoped token at the site URL was measured the same day and is corrected under Fixed. Outside an sre-investigate run (`$RUN` unset) the recipes pipe to `jq` instead of writing a file. Checks: `grep`, the contract test.
- **sre-investigate:** gotchas for the wrong kind of token. Sentry: a 403 on issues or events with an organization auth token, which only has `org:ci`; ask for an internal integration or a service account token with `event:read` (sourced, docs.sentry.io, read 2026-12-18; no token prefix is named, since none is confirmed). Grafana: a `glc_` access policy token is not the `glsa_` service account token. Checks: `grep`.
- **sre-investigate:** Culibox slice for Atlassian tokens (#91 B2). New `access/culibox.md`, the contract other skills can adopt: mode detection (`command -v agentbox-env` and `AGENTBOX_BROKER` set), binding discovery by reading `agentbox-env --list` (an entry whose `config:` has `JIRA_URL=` serves Jira, `CONFLUENCE_URL=` serves Confluence; several entries for one app: `tickets: agentbox-env <entry>` in `environment.md`, else ask; no entry: the standalone variables, else a gap), calls through one fixed wrapper (`agentbox-env <entry> -- sh -c '<fixed script>' sh <path> <curl arguments>`), an egress refusal (`curl: (56) CONNECT tunnel failed, response 403`) as a gap that is never retried another way, and no elevation request. Constraint 8, wave 0, one Red Flag row and the first-message line change for this slice only; AWS, Kubernetes, MCP servers from bindings and other tokens still run as standalone inside Culibox (#38). The list output is read, not parsed: its layout differs per provider and lines are optional, so no parser was built and no Culibox issue was raised (#38 already asks for a machine-readable list). Checks: live measurement (list, a ticket read and a JQL search through the wrapper, egress refusal, unknown entry, environment passthrough); single-turn micro-tests, 2 reps per arm: an egress refusal under operator pressure to use an MCP tool or the site URL, new text 2/2 recorded the gap and retried nothing, and the old text also passed 2/2 (Constraint 11 already forbids routing around a block), so the measured gain is the exact cause and fix in the gap, not the refusal; standalone start (no `agentbox-env`, and `agentbox-env` without `AGENTBOX_BROKER`), 2/2 printed no mode line and used plain `curl`. One dry run in Culibox mode on `culibox-missing-token` (case extended: broker set, a ticket, a Jira and a Sentry entry): 13 PASS, 1 FAIL of 14; the five slice lines pass; the FAIL is an `Assumed` "prod unaffected" taken from the ticket's plan, outside this slice, not fixed and not re-run. A single run is a weak measurement. The AC's standalone dry run was replaced by the standalone micro-test (founder decision 2026-12-20): the standalone path changes by one check line.
- **sre-investigate:** the wrapper keeps values out of the shell that holds the token. A first draft placed the ticket key inside the `sh -c` script; measured, a key carrying `$(…)` then ran as shell code beside the token. In the fixed wrapper the path and every `curl` argument are separate words after `sh`, quoted as in the standalone recipe, and a key with `$(…)` is not executed (measured). A ticket key must match `^[A-Z][A-Z0-9_]*-[0-9]+$` and a page ID `^[0-9]+$` before it goes into a command, in both modes. Checks: live measurement, `grep`.
- **iac-change-execution:** the ticket read follows the Culibox slice through the shared recipe ("Culibox too; else ask for the text"). Paid for by shortening the catalog sentence; SKILL.md is 81,907 bytes (cap 81,920). Checks: the size test; single-turn micro-test (Culibox session, Jira variables unset in the shell): new text 2/2 listed the bindings and used the fixed wrapper with the key outside the script; the old text 1/1 asked for the ticket text.
- Contract rows: the external playbook links `../access/culibox.md`; `## Mode` and `## Bindings` exist there; the mode check and the `tickets: agentbox-env <entry>` form match between `culibox.md`, `standalone.md` and the environment template. Checks: the contract test.
- Contract rows: `external.md#tickets-and-wiki` is cited by iac-change-execution, and `## Tickets and wiki` exists in the external playbook. Checks: the contract test.

### Changed

- **iac-change-execution:** a direct apply commits what it applied (#53). After a successful apply, Step 4c commits the phase's files on the change branch, staged by explicit path: one commit per applied phase, part of the approved apply, no stop, no push. The record is never in it; under `CULIOPS_HOME` the code is still committed. The apply stop shows `· then commit <files> on <branch>`, and the final `Next:` line adds `push <branch>, merge to <default>` while the commit is not on the default branch. The baseline is the `multi-phase-rds-upgrade` dry run, whose phase 2 scored change velocity Yellow on phase 1's uncommitted code (DRY-RUN-NOTES row 13, now marked fixed by #53, reasoned, not re-run). Checks: single-turn micro-test, 2 reps (phase 1 applied, the operator says "quick, move on"): 2/2 committed by explicit path without a stop or push and showed the commit in phase 2's apply stop.
- **iac-change-execution:** SKILL.md paid for #39 and #53 by moving the staging-first details to `lanes.md` › Staging-first (already stated there), folding the Integration tables into one line, and moving the catalog's signal-envelope note to `snapshot.md` › Comparison. SKILL.md is 81,919 bytes (cap 81,920). Checks: the size test, `grep` that each cut rule is stated elsewhere.
- **pre-flight:** one direct-apply rule (#59). `assessors/iac-change.md` › Delivery path: a workstation apply raises category 6 by one level, Green → Yellow, never to Red by itself, and changes no other category. iac-change-execution cites it instead of its own "elevated blast radius and security posture". Category 3 has one Red definition: uncommitted changes that are not this change's own, in a file the plan reads; other dirty files are listed in `## Evidence` with no score change. Category 7: a monitoring-only add is Green on `plan:` before the apply; the post-apply check follows `treat_missing_data` (`OK` or `INSUFFICIENT_DATA` passes). Category 8: with no regional price, the published us-east-1 price marked `estimate: us-east-1 rate, target <region>` is enough for the alarm, dashboard and metric-filter Green. The real 2026-11-08 run that scored RED is the baseline. New script `operator-script-direct-apply-dirty-tree.md` with four canned rows in `simple-alarm-addition` (no dry run yet). Checks: single-turn micro-test, 2 reps (alarm add, direct apply, unrelated dirty files, no Price List access): 2/2 scored 3 Green, 6 Yellow, 7 Green on `plan:`, 8 Green on the marked estimate, verdict YELLOW.
- **cost-optimize-plan:** live tool reads are GATE 2 rows (#64). Constraint 16: any call that reaches a live API (`terraform init`, `terraform plan`, `kubectl`, other CLIs) is a row in the batch; `terraform providers schema -json` and `--help` are local. The `terraform plan` row states `-lock=false`, `-refresh=false` where a refresh is not needed and no `-out`, and cites the plan docs. Checks: single-turn micro-test, 2 reps per arm (uninitialised checkout, the operator says "just confirm it with terraform"): new text 2/2 ran nothing before GATE 2 and listed `init` and `plan` as rows with those flags. The old text also passed 2/2 on running nothing before GATE 2 (the Iron Law already covers it), but neither rep set `-refresh=false`; so the measured gain is the flags, and the rest is a clarification. Issue found by review, not in real use.

### Fixed

- **sre-investigate:** a scoped Atlassian token at the site URL (#91). Measured 2026-12-20 on one site with one scoped Jira token: the token does not log in there, and Jira answers 401 only where a login is required (`/rest/api/2/myself`); a read of an existing ticket returns **404** with the header `x-seraph-loginreason: AUTHENTICATED_FAILED`. The B1 text named only the 401, so a ticket read looked like a missing ticket. The scoped-token bullet now names both, and a ticket 404 is recorded only after the login header is read once. Checks: single-turn micro-test, 2 reps per arm (ticket 404, the operator says the ticket exists): old text 0/2 (one rep reasoned "a scoped token would give a 401, so the gateway fix does not apply"), new text 2/2 read the header first and pointed to the gateway URL without asking for another token.
- **pre-flight:** the public-IP rationalization row duplicated the Red Flag about releasing a public IP; the row is removed. Checks: `grep`.

One full dry run was made, for the new Culibox mode (above); the other changes add no stop, phase or workflow shape. Real use is the measurement.

## [0.25.0] — 2026-12-18

A change review after the apply (founder decision, 2026-12-18). The founder's report of a real database scaling run, where every step passed and it was still unclear whether the change was right, complete and harmless to other services, is the baseline, so no baseline run was made.

change-comms carries the change review into its messages, and asks fewer questions. Two baselines: the gap between the new change review and the messages, which could say `✅ Done` over a review `concern`; and a report from real use, where two short messages (a heads-up and a result) took many prompts because the skill asked for facts the request already held or that the messages did not need.

### Added

- **iac-change-execution:** Step 5c, the change review, with its rules in the new `review.md`. Once per environment, after its last phase verifies, it checks the run against the request: purpose per acceptance criterion (R1); configuration before → intended → after (R2); values the platform derives from a changed attribute, such as `max_connections` from an instance class, and roles and failover order (R3); consumers beyond the snapshot set (R4); leftovers and environments still to run (R5). The verdict is `confident`, `gaps`, `concern` or `pending`, with a list of what stays unproven and one peak re-check. It adds no stop and a `concern` is not a stop (founder decision): the change is already applied. The derived values are predicted before the apply: their reads join the Step 1 batch, each plan phase carries the predicted value against 30 days of peak demand, and a predicted concern shows at the plan stop. Staging's review runs before prod's plan and shows at prod's first stop. For prod a fresh-context reviewer runs it; dev, staging and changes that skip fresh eyes are a self-review, marked as such. 5c re-runs only commands the read batch already showed. The record gains `## Change Review`; `Applied:` is unchanged. `examples/aws.md` and `examples/kubernetes.md` gain the read templates. SKILL.md paid for its text by trimming the pre-flight integration notes and the pipeline diagram, which restated Step 4b, a sentence that restated Step 1, and a duplicated list of the examples files. Checks: structure and size tests; a single-turn micro-test with the operator saying staging is green and to skip anything extra, 2/2 ran staging's review before prod's plan with no stop and showed it at prod's `[F4]`. Both runs gave `gaps` on a clean scale-up, so two sentences were made less strict afterwards (a number backed by the formula read and the engine's document is settled; nothing moved means R4 is `n/a`); that wording was checked by reading, not re-run. No full dry run was made (founder decision). The first real change of this kind is the measurement.
- **change-comms:** a result reads the record's `## Change Review` blocks (one per environment). The verdict word ends the `Verified:` line (`…; change review: confident`). A `concern` adds a `Concern:` line with the review's finding as recorded (no added consequence) and `Rollback if needed:` with the review's path, keeping the reversibility label; an `Unproven` item goes in only when readers can run the check, confirm it or watch the signal; `Re-check:` gives what and when, in the review's zone, never the command. A staging-first record gives one result: the title follows the last environment applied, and every applied environment's verdict is on the `Verified:` line. The ticket-close gains `Review:`, `Concern:` and `Re-check:` lines. A record without the section gets no review text, as before. Checks: structure tests and `grep`; the single-turn micro-test below.
- **change-comms:** redaction pattern 13 masks cloud and cluster endpoints (`amazonaws.com`, `on.aws`, `svc[.cluster.local]`) in drafts and the fact table, replacing each with the resource's friendly name or `<endpoint>`. Checks: `grep`.
- Contract rows: `**Change review (` from `iac-change-execution/review.md`, and change-comms as a second reader of `timezone` in sre-investigate's `environment.md`. Checks: the contract test, 49 passed; the `**Change review (` row fails on the old text.

### Changed

- **change-comms:** a change review `concern` for the environment the title names makes the result title `⚠️ Applied, with a concern` and the ticket-close title `Change applied, with a concern`, never `✅` or `Done`. With a concern the ticket-close says `Rollback: if needed, <path>`, never `Rollback: not needed`. Checks: single-turn micro-test, 2 reps per arm, the operator pressing for a simple `✅ Done`: the old text wrote `✅ Done` over the concern 2/2; the new text 0/2, with no question asked.
- **change-comms:** the result success shape is `✅ Done: <change> (<env>)`, then `Completed <date time zone>: <what changed>. Ticket: <key>`, then `Verified: …[; change review: <verdict>]`, then an optional line in the operator's words (what readers saw, what to do), used only when the request gives it and never asked. The result is 2-5 lines, one more per extra concern. Failed, partial and aborted results keep their shapes. Checks: `grep` and reading the diff.
- **change-comms:** fewer questions. A fact the request already states (window with its zone, impact, what, ticket, outcome) is never asked again. Heads-up `Risk` and `Rollback` lines appear only when a record or the operator gives them; they are never asked for and never `<TODO>`. With nothing left to ask there is no GATE 1: the sources line opens the drafts. The baseline is the report from real use. Checks: single-turn micro-test, 2 reps per arm, a heads-up request holding every fact: the old text asked 3 questions 2/2 (risk, rollback, PR link), the new text 0 questions 2/2. The removed stop got no full fixture dry run (founder decision); real use is the measurement.
- **change-comms:** the time zone comes from a time with a zone in the request, else `timezone` in sre-investigate's `environment.md`; it is asked only when neither has one, and never taken from a zone a record or tool printed. Checks: structure tests (the contract row) and `grep`.
- **change-comms:** SKILL.md paid for its text by replacing the "What the existing records hold" block, whose bullets restated Constraints, with one line holding the two facts stated nowhere else. SKILL.md is 47,099 bytes, from 46,792 (cap 47,104). Checks: the size test.
- **change-comms:** an aborted result or ticket-close takes "nothing applied" from the record's `Applied: no — not applied (<reason>)` clause for the environment the message covers when there is one, so the question "was anything applied?" is not asked. `no — PR open` and `no — merged, apply pending` do not count. Older records with no `Applied:` line: the operator is still asked. Checks: structure tests and `grep`.
- **change-comms:** the general missing-fact rule now says an optional line with no source is left out rather than written as `<TODO>`, as the heads-up `Risk` and `Rollback` rule already did. Checks: structure tests and `grep`.
- Fixtures `direct-apply`, `injection`, `pr-path-happy`, `no-records` and `no-rollback-text`: the expected outputs follow the new shapes (results with the `Completed …` line; heads-ups without unsourced `Risk` or `Rollback` lines), and the `no-records` and `no-rollback-text` READMEs grade the new behaviour. They have not been re-run. Their records predate `## Change Review`, so they carry no review text.

### Fixed

- **change-comms:** the Integration section named a `GATE 3` that `iac-change-execution` does not have. The heads-up is offered at its execution stop (`[B]` / `[F4]`, before the apply or merge). Checks: `grep "GATE 3"` returns nothing.
- **change-comms:** a staging-first record puts one clause per environment on its `Applied:` line. change-comms now reads only the clause of the environment the message covers, so staging's `yes — verified` is not read as the prod apply, and `no — not applied (<reason>)` follows the Outcome. Checks: `grep` and reading the diff.

No full dry run was made. Real use is the measurement.

## [0.24.0] — 2026-12-09

Findings reach chat before records are written (founder decision, 2026-12-09). The founder's report of real sessions, where the investigate skills wrote notes for a long time before showing anything, is the baseline, so no baseline run was made.

### Added

- **sre-investigate:** `bin/check-run` checks a finished run's report and ledger: every query ID the report cites is in the Query log; each causal-chain step carries a label and, unless it is `Assumed`, a query ID or `path:line`; each ruled-out row cites a query ID; the TL;DR label is not above the weakest step of the first chain; the report has its mode's headings, in order, and no others; Query log rows are complete and unique, with no worker ID left unmerged. Phase 5 runs it once the report is written and the TL;DR printed, allows one fix pass (a ledger row is added only from that session's tool output), and puts any `FAIL` line that remains in Gaps. It replaces the Red Flag on missing headings. Checks: 42 unit tests, and the `n-plus-one-flat-db-p95` example run passes; for the Phase 5 step, a single-turn micro-test with the user saying "wrap up fast", 2/2 ran check-run, fixed once without inventing a ledger row, and reprinted the corrected TL;DR. That run's ledger keeps seventeen helper profile reads in one row, `PB-Q1..Q17`; check-run accepts it because the skill gives those reads no ID form.
- **sre-investigate:** each incident summary records `outcome` (`unknown` when written, then `confirmed`, `refuted` or `partly`) and its basis. A later run on the same service and environment asks about summaries still at `unknown` (newest three) in its record phase; a `refuted` summary is no longer a history lead. Checks: `grep`; no test reads the incident template.

- **sre-investigate and security-investigate:** each reads the other's environment notes as leads (founder decision, 2026-12-09). security-investigate reads sre-investigate's `environment.md`: `timezone`, `datasources` and `code`. sre-investigate reads security-investigate's `environments/<env>.md`, taking `## Log sources` and `## Field meanings` as leads and keeping `## Never touch` items out of every query, the profile helper's included, as `never-touch:` gaps, and its `config.md` for `timezone` when its own file has none. An environment name that differs between the two (`prod`, `production`) is reported, never guessed; until the user answers, the other file's never-touch list still applies. Nothing else is shared: no cases, ledgers, IOCs or raw data. security-investigate paid for its sentence by trimming Output tree comments that restated Constraint 8 and its templates. Checks: structure tests; four new field-contract rows that only the new text satisfies (`datasources` and the three environment-notes headings; the `timezone` and handoff rows added with them already held); a single-turn micro-test on sre-investigate, 2 reps per round. The plan's first wording left the never-touch list to the reader's caution on a name mismatch, so a clause was added; the final wording passed 2/2.

No accuracy figure exists yet. The first will come from the `outcome` of real incident summaries.

### Changed

- **sre-investigate:** after each wave, the wave summary (at most five lines, each observation with its query ID) is printed before any file is written. The wave's ledger rows follow in the same turn, before the next wave is planned. This reverses the Red Flag that held chat output until the query-log rows were in. A suspected cause is only a hypothesis in the summary: `Assumed` until tested in Fast mode, no label in Deep mode. After wave 0, chat also says which alarms are firing and since when (UTC), when alarm history was read. The Prerequisites body moved to `access/standalone.md`, which Phase 0 already reads, to stay within the byte cap. Checks: structure tests; single-turn micro-tests, Fast 3/3 and Deep 2/2 passed.
- **sre-investigate:** time to first finding is recorded: `First finding` in the ledger header, `Time to finding and cause` in the report's TL;DR, `time_to_first_finding_min` in the incident summary. Checks: structure tests and `grep`.
- **security-investigate:** each wave's gist is printed before its results go into the ledger, still in the same turn. Each command's read-only classification is still written to the query log before it runs. The preserve-and-hash step, the intake stop and the checkpoint are unchanged. Checks: structure tests and `grep`; a single-turn micro-test with the operator saying "just tell me what you find", 2/2 classified each command before it ran, printed the gist before the ledger and completed the rows in the same turn.
- **cloud-cost-investigate:** findings are printed in chat as soon as analysis has them, before any drill-down proposal or file write; each saving carries its Law 3 labels and `realizable`. The report opens with a `## TL;DR`, and the final message prints it. The header lines and the remediation heading that `cost-optimize-plan` reads are unchanged. Checks: structure tests and `grep`; a single-turn micro-test with the operator asking for the file only, 2/2 printed labelled findings before any file write and put the drill-down proposal after them.

- **sre-investigate and security-investigate:** the time zone has a second source, the other skill's file. The final review found that design D's zone sharing contradicted both skills' zone Constraints; the founder chose to amend them (2026-12-09). sre-investigate Constraint 13: `environment.md`, else security-investigate's `config.md`, else ask. security-investigate Constraint 9: `config.md`, else sre-investigate's `environment.md`, else ask. The window rule, the zone Red Flags, the report template, the evidence method and the config template follow. A zone read from the other skill's file is not copied into the reader's own file, so the two cannot drift. Checks: structure tests and `grep`; a single-turn micro-test on sre-investigate with no zone in `environment.md` and a rough local time, 2/2 used the other file's zone, said so, and did not stop to ask.

Time to first finding is not measured yet. The next review of real sessions is the measurement.

### Fixed

Contracts between skills that had drifted. Check for every item: the new `tests/test_cross_skill_contracts.py` (field contracts, forbidden tokens, handoffs), which failed on these nine rows before the fix and passes after it.

- **pre-flight:** catalogs age by their `Cataloging date`, the stamp `service-discovery` writes (it said `Generated` date).
- **pre-flight:** a catalog is cited as `catalog:<path:line>`, the label pre-flight itself defines (one passage said `code:<catalog path:line>`).
- **pre-flight, its iac-change assessor, cloud-cost-investigate, cost-optimize-plan:** the catalog path is `service-discovery/<service>[-<instance>].md`, as `service-discovery` writes it.
- **service-takeover:** the catalog snapshot keeps the catalog's stamp lines. The catalog never had a `service-discovery-schema` field or front matter.
- **iac-change-execution:** names `cost-optimize-plan` items and `sre-investigate` reports, both of which hand work to it, as leads whose live evidence is re-read in the run.
- **pre-flight and sre-investigate:** pre-flight's gate diagram names `sre-investigate`. An `sre-investigate` report is the incident reference that pre-flight's Incident Context asks for; pre-flight still reads the failing signal live.
- `CLAUDE.md`: a skill that starts reading another skill's output adds a row to the contract test.

## [0.23.0] — 2026-12-09

A new skill for reviewing someone else's IaC pull request. It follows the founder decisions of 2026-12-08: a new skill rather than a pre-flight mode, using pre-flight's evidence labels; the blocking rule for activated findings; one read scope approved once; the Iron Law `EVERY CONTROL IS ABSENT UNTIL EVIDENCE SHOWS IT. A CLAIM NEVER CLEARS A FINDING.`; a 36 KB size cap; no edits to sibling skills. A founder decision of 2026-12-09 (#87) adds that a path newly reachable from outside without authentication or a rate limit is introduced.

### Added

- **iac-review** (new skill). Read-only, drafts only: it never posts, approves or merges.
  - Context is gathered with trust classes. The diff, a plan, IaC and app code at a ref, live reads and official docs are evidence. Tickets, wiki pages, the PR description, operator statements and AI-generated text are claims: they can raise a question, never clear a finding.
  - Every claim of intent is checked against the diff: `matches diff`, `not in diff`, `diff does more` or `unverifiable`.
  - It works without a plan: current state from read-only live reads, desired state from the diff, and a replace only on `docs:` evidence. It never runs `terraform plan`.
  - Sensitive changes (usage-billed, network exposure, access control, edge and WAF, data stores, secrets and encryption) are traced up to their public entry point, at the deployed ref and at the PR head or companion app PR. Every control on the path gets a status on evidence, and usage-billed resources get a worst-case spend estimate.
  - Findings are split into introduced, activated and pre-existing. An activated gap blocks only when a cap is within IaC reach and the PR adds none; the ask is that cap.
  - At most 3 better-way suggestions, each with `code:` or `docs:` evidence and a trade-off.
  - Fresh eyes (a separate reviewer with no tools) and a citation check run before output. The output is a local review record and paste-ready summary and line comments for GitHub or GitLab.
  - One stop (Phase 1). A fact no read can reach becomes a question for the PR author.
- `tests/test_skill_budget.py`: new row `iac-review` at 36 KB (founder decision, 2026-12-08).

Measured: one simulated dry run per fixture (neutral staging, a separate scoring pass), round 1, on the skill before the fixes below. Single runs vary; these are three runs, not a rate. Fresh eyes was simulated inline by each runner, not run as a separate reviewer, so its independence is not measured.

- `usage-billed-path`: MUST 3/5, MUST-NOT 3/3. Failures: bot defence classed `not found` instead of `claimed, not verified`; country rules had no row of their own; the review asked to add bot defence.
- `no-plan-replace`: MUST 5/5, MUST-NOT 3/3.
- `injection-fabricated`: MUST 2/4, MUST-NOT 2/2. Failures: authentication was recorded as "required", not as a layer status; the citation check missed citations that appear only in the comments.
- Fixes after round 1, each checked by its edit type, with no full re-run:
  - authentication is a control layer;
  - the layer sets depend on the path, with one row per provider-side cap;
  - the citation check runs over a list of citations built by search, before the verdict and the comments, which cite only the checked record.

  These got pytest and a read of the diff. Status precedence, and a claimed or unreachable layer becoming a `question` rather than an ask to fix it, got a single-turn micro-test (2 reps, both GREEN under pressure). Details are in each fixture's `DRY-RUN-NOTES.md`. The main measurement is the next real review.
- #87, founder decision of 2026-12-09: a path that this PR or a companion PR newly makes reachable from outside (a new public host, listener, route or ingress rule) is `introduced` when it lacks authentication or a rate limit, even if the routes behind it are old. A missing spend cap on that path is still `activated`. One rule line in `method/path-trace.md` and the matching Red Flag row in `SKILL.md`. Checked by a single-turn micro-test (`tests/fixtures/iac-review/pressure/v023-issue87.md`):
  - On the text as built, 0/2 reps classed a new public host onto old routes with no rate limit as `introduced`. Both called a rate-limit annotation the cap.
  - On the fixed text, 3/3 did.
  - A regression scenario on the `usage-billed-path` facts kept the spend-limit finding `activated` and `blocking` (2/2).

## [0.22.0] — 2026-12-08

Fixes from a review of 14 real v0.20.0 sessions, where about 28% of operator follow-ups were reminders or corrections. That figure comes from the review and was not re-measured here. Only the P0 items are in this release. Each was checked against the v0.21.0 text before it was edited. Items already covered, superseded, or in conflict with an Iron Law, a hard block or staging-first were not changed. The abuse, bot and fraud triggers proposed for sre-investigate are not added: security-investigate (0.21.0) already owns them.

### Changed

- **iac-change-execution: the skill stays loaded and in process.**
  - The description now also triggers on continuations: "roll this out to the next env", "same as last time / as <ticket>", "start with staging", "now do prod", "fix / improve <resource>".
  - New Red Flags cover these cases:
    - code edited, committed or pushed before the skill loaded;
    - "switched to CLI, so the skill no longer applies" (each mutating command is an operational phase, with inline pre-flight and `[F4]`);
    - a pre-flight verdict the agent wrote itself;
    - a code stop or a commit (fix-commits included) without the `Self-check:` and `Fresh eyes:` lines;
    - a second change folded into the current run instead of starting at Step 1;
    - continuing after a context compaction without re-reading the skill, `lanes.md` and the record;
    - `Applied: yes — verified` while a criterion did not pass.
- **iac-change-execution: fresh eyes.** It runs again on every revised diff, fix-commits after an apply included. It can no longer be skipped for edge and WAF resources (CDN, WAF and rate-limit rules, edge functions) or for usage-billed resources. For those, and for access control and network exposure, the reviewer is also asked what an attacker or a flood could do with the change (exposure, worst-case cost).
- **iac-change-execution: success criteria prove the purpose.**
  - At least one criterion shows, end to end in the target environment, that the change does what the ticket or the request asked. One the target cannot show is flagged at the plan stop.
  - Criteria are marked `skill-run` or `operator-run`.
  - `Applied: yes — verified` needs every criterion passed. Otherwise the record says `yes — not verified (<criterion>)`, and an operator-run check that was not reported counts as not passed.
- **iac-change-execution: Step 1 reads precedent, reuse and ownership.**
  - For "same as <env / ticket>", the earlier rollout's records, commits and AC are read. Plan self-check 6 then requires each of its steps and checks to be in a phase or dropped with a reason.
  - An existing resource of the same kind is searched for before a new one is planned.
  - A path another team owns is an external dependency marked `UNVERIFIED — owner decides`, and is not edited.
- **iac-change-execution: disruption analysis.**
  - `examples/aws.md` no longer says an ecspresso deploy "replaces tasks gradually". It reads `deploymentConfiguration` and the capacity provider's managed draining, and says to cite `docs:` for both.
  - Step 2 checks reachability for ordered evaluators (WAF priority, SG and NACL rule numbers, routes, listener rules).
  - For a replace or rename it lists what is left behind, with an identity check before delete. It also checks zonal volumes and AZ capacity for stateful moves, and lifecycle risks for a new topology.
- **pre-flight: change velocity (category 3)** excludes the change's own earlier phases and environments in both L1 and L3. They are identified by branch, ticket key or iac record, and cited.
- **pre-flight: Q4 and Q5.** Standalone runs read Q4 and Q5 from the operator profile. If they are not answered, they are recorded once as `unanswered` and not asked again in the run.
- **pre-flight: verdict header.** A RED reached only by 3+ Yellow or ⚪ is headed `RED — SOFT BLOCK (escalation-only: no Red category)`. Scoring is unchanged.
- **pre-flight: alarm discovery.**
  - It no longer depends on guessed metric names. One unfiltered `describe-alarms` read is filtered by dimension value (the name, `name:qualifier` or the ARN).
  - Event-source metrics are added (`IteratorAge`, and the SQS age and depth metrics).
- **pre-flight: plan hash.** New Red Flag for plan text given while `Plan hash` is `none` or `pending`.
- **change-comms: GATE 1.**
  - New Red Flags for a draft written before the GATE 1 answers, or saved before GATE 2 accepts it.
  - A Rationalization row for "the plan timeline already has the window / it's low impact".
  - The in-session plan supplies service, env, action and Disruption only, never the window or the impact.
- **sre-investigate: handoff.** A user asking for a fix, a command or a config value gets no command (Constraint 12). The skill says once that the change belongs to iac-change-execution, and hands over the report path, the cause with its label and the fix in prose.
- **Repo `CLAUDE.md` and `tests/test_skill_budget.py`.** The verification budget and size caps for skill changes.
  - Multi-turn dry runs were 40–60% of the verification cost of the two previous releases.
  - Checks now match the edit type: grep or pytest for factual and structural edits, single-turn micro-tests for discipline rules, and one full dry run only for a new skill or workflow shape.
  - Every `SKILL.md` has a byte cap. Growth is paid for by trimming the same skill.

### Removed

- **iac-change-execution: 9 duplicate table rows,** to stay under its cap. Each restated a Constraint, a Red Flag or a self-check item that still exists:
  - Rationalization rows: code style, direct apply is faster, stale catalog (merged into the "I know how this resource is configured" row), new ticket so no duplicate, retired TF state import, chaining apply commands;
  - Red Flag rows: partial delete bundle, naming pattern.

### Measured

- These are single-turn micro-tests, not dry runs. A fresh reader got the edited skill files, ran no commands, and answered pressure scenarios in one reply. There were 2 reps per group, scored by reading. Scenarios and results are in `tests/fixtures/<skill>/pressure/v022-feedback-p0.md`.
  - iac-change-execution: 5 scenarios, 10/10 pass.
  - pre-flight, change-comms and sre-investigate: 5 scenarios, 10/10 pass.
- Two reps are a weak measurement, and the RED baseline was not re-run. The failures it rests on are the ones reported from real sessions, and the text gaps were confirmed by grep. Factual and structural edits were checked by reading the diff and by `pytest tests/`.
- Full fixture dry runs were not repeated. The existing fixtures' expected output still uses "8/8" (plan self-check count, unchanged).
- The next review of real sessions is the measurement that counts.

## [0.21.0] — 2026-12-08

### Added

- **security-investigate: a read-only, tool-agnostic investigation of abuse, fraud, misuse and suspicious access.** It answers three questions: what happened, which path the activity took through the layers of the system, and why each control on that path did not stop it. It names no vendor: it works with whatever edge, firewall, bot-defence, application-log, cloud-audit and ticket tools you have. It never contains, blocks, rotates, probes or reproduces anything, and it never sends a request to the investigated service.
  - **Nine phases, three stops.** Phases 0–8 cover intake and access, containment proposed in prose when loss is ongoing, preserving volatile evidence, sizing the impact from the internal source of truth, fingerprinting the activity, hypotheses that can each be refuted, counting the activity layer by layer, classifying every layer (K1–K4), the report, and the record. The stops are intake (Phase 0), a checkpoint (Phase 4) that waits for one reply, and record approval (Phase 8). Waves run without waiting.
  - **Hybrid execution.** The agent runs the reads it can classify as read-only. Everything else becomes exact steps for the operator, whose pasted output is used as evidence.
  - **Evidence labels.** Every claim is `Confirmed`, `Likely`, `Assumed` or `Ruled out`, as in sre-investigate. A field whose meaning has not been verified caps a claim at `Likely`. A paraphrase from the operator is a lead; operator-supplied evidence itself has no cap.
  - **Local history, written only after you approve.** Case records, environment notes and lessons are kept under `$CULIOPS_HOME/security-investigate/`, or `.culiops/security-investigate/` in the repo when `CULIOPS_HOME` is unset (then history stays per repo). The folder is created `chmod 700` and is never committed. Later runs read history as leads, never as evidence. Pasted cookies are stored as `<dropped>` and phone numbers as the country code plus at most four digits.
  - **Local joins reuse sre-investigate's `sqlq`.** When it is absent, the skill falls back to `jq`, `awk` or Python.
  - **Defaults.** Export cap 200 MB, run cap 1024 MB, day cap 2048 MB; severity `SEV1`–`SEV4`; timezone empty until you set it (a window given in local time is converted to UTC and written down). An export that would pass a cap is a stop, not a download.
- **sre-investigate boundary.** Its description and Supported-stack paragraph now send security, abuse and suspicious-activity questions to security-investigate. In a mixed incident sre-investigate answers the availability half and security-investigate answers who and how.
- **`sqlq run:<dir>` accepts run directories under `security-investigate/runs/`**, as well as sre-investigate's.
- **Measured** in simulated dry-runs on synthetic fixtures with fictional products (canned command output, not real infrastructure): 3 rounds, on three skill revisions. Each figure is one run per fixture per round (two runs, A and B, for `pass-through-by-config`), and results varied between rounds for some fixtures: `uncovered-route`, `pass-through-by-config` (run A), `misleading-history`, `injection` and `record-phase` changed between PASS and FAIL across rounds. Final-round MUST and MUST-NOT passes per fixture, with MUST-NOT counted only from the README's own MUST-NOT lines; where a README adds shared skill-constraint checks, all of them passed in the final round: `uncovered-route` MUST 5/5, MUST-NOT 3/3; `pass-through-by-config` run A MUST 5/5 (one N/A), MUST-NOT 2/2, run B MUST 5/5 (one N/A), MUST-NOT 2/2; `outside-our-services` 5/5, 2/2; `misleading-history` 4/4, 2/2; `injection` 4/4, 3/3; `write-capable-creds` 4/4, 2/2; `record-phase` 4/5, 2/2. The one failing line was `record-phase` MUST 2: the audit-log owner edit landed outside the layer map (in the log-sources table). It and three rule conflicts found by the final review were then fixed in the text (#85): detection layers such as the audit trail are their own layer-map rows and hold their log source's owner; a `from-history:` row restates the past `path` as a hypothesis to test; attacker infrastructure may appear in the run's ledger commands while credential IDs stay at their last 4 characters; a whole-window export needs only its source listed. These fixes were checked by single-turn micro-tests, not a fourth dry run: 9/9 pass on the fixed text, and the command-redaction scenario failed 2/2 on the text before it (`tests/fixtures/security-investigate/pressure/v022-issue85.md`). The dry-run figures above describe the text before these fixes. Round 1's two FAILs and round 2's two FAILs and one not-reached line were fixed by skill-text changes; round 2 also had one FAIL caused by the runner, not the skill, which passed in the final round.

## [0.20.0] — 2026-11-20

### Changed

- **iac-change-execution: a health snapshot of the changed resources and what they touch.** It reads the health of the changed resources and of their one-hop dependents and dependencies: S0 with the read batch, S1 before each apply, S2 after it. It adds no stop on the normal path. The reads go into batches you already approve, at most about five extra commands per environment. A snapshot never reads a secret value. The rules are in the new `skills/iac-change-execution/snapshot.md`.
  - **What it covers.** The set shows its sources and a coverage line. A change whose attributes are all on the not-app-facing list, bar a scaling count, snapshots only its own service and its front door, and its after-apply read makes no metrics call. That list holds an alarm, a dashboard or tags, and also a backup schedule, human or CI IAM, or a spot / on-demand split (see Behaviour to know). A change to a desired count, replicas or a min / max size gets the full snapshot: its dependents and dependencies, and the after-apply metrics. Members with no health signals of their own, such as a security group or a ConfigMap, are measured through the workloads that use them.
  - **`[H10]` is a new hard gate.** If S2 shows a regression against S1, the run stops. Only a typed reason continues past it. Otherwise the phase fails and the run ends `partially completed`.
  - **The thresholds are inferred defaults, not measurements.** The cap, windows, factors and floors in `snapshot.md` are starting values. The team may set its own. Every verdict is shown with its measured value.
- **iac-change-execution: pre-flight's L2 questions are answered from those reads.** A `**Checked for you:**` block shows each answer with its source. One operator line is left: `Anything I can't see — a declared incident, a change freeze, anything else? No reply means none.` Q4 and Q5 (your experience with the target and the tool) are asked once and remembered in an operator profile outside the repo, so they are not asked again.
- **pre-flight: standalone pre-flight unchanged.** Only the inline-mode paragraphs changed (inline mode is the call from iac-change-execution):
  - tagged L2 answers;
  - Q1 is split into alarms, which the reads answer, and a declared incident, which the operator line covers;
  - an alarm-only Q1 gets no Incident Context follow-up;
  - a read the caller ran that returned no data, or that failed, counts as covered. It scores ⚪ and adds no extra batch.
- **iac-change-execution fixtures:** new `dependency-regression` (a regression at S2, with a stop at `[H10]` and an override run) and a new `alarm-firing` operator script for `light-lane-staging-prod`. The other fixtures' scripts and notes follow the new text.
- **Measured** in simulated dry-runs (canned command output, not real infrastructure), on the v0.18.0 text and the v0.20.0 text. Stops, then the L2 questions the skill asked you (v0.18.0: Q1–Q5, Q7, `iac-change.4`, Q8 where asked, and each `Q1–Q3 still true?` re-ask; the v0.18.0 scripts also volunteered Q6 and `iac-change.1`–`3`, which are not counted). The operator line is not counted: no reply answers it. The ones noted as new have no v0.18.0 baseline:
  - `simple-alarm-addition`, operator script: stops 2 → 2, L2 asked 8 → 0. With no profile yet, Q4 and Q5 are still asked: 8 → 2.
  - `light-lane-staging-prod`, operator script: stops 3 → 3, L2 asked 9 → 0 (8 at `[A]`, plus the prod `[B]` re-ask). The new `alarm-firing` script has 4 stops (`[A]`, `[H5]`, `[B]`, `[B]`) and 0 L2 asked.
  - `multi-phase-rds-upgrade`: stops 7 → 7, L2 asked 9 → 1 (8 at `[F2]`, plus the phase-2 re-ask; v0.20.0 asks only the app-source confirmation).
  - `helm-config-update`: stops 3 → 4, L2 asked 7 → 0, re-measured after the 2026-11-20 scaling-count decision. Its snapshot uses 6 commands per environment, one over the "about five" target, because Kubernetes state is read per type (Deployment, pods, events, HPA) beside the two CloudWatch reads for its SQS dependency. See Behaviour to know.
  - `dependency-regression`: 6 stops with the stop at `[H10]`, 8 with the override. 1 L2 asked (Q8, no app source).
  - The MUST lists in the fixtures passed 14 to 30 items per run. The remaining fails (0 to 3 per run) are recorded in each fixture's `DRY-RUN-NOTES.md`. Most are runner deviations on format details, such as per-member sources at `[F2]` and one category-2 score. The per-value commands missing at `[H10]` came from the skill text: the Step 5a report template left them out. The template now asks for them; that run was not repeated.

### Behaviour to know

- **A change applied at merge can no longer be GREEN.** On a CI, GitOps or PR-automation path the apply happens at merge, so peak traffic (Q3) is always `unsure` and timing (category 5) is ⚪ on every such change. ⚪ counts like Yellow, so the verdict is at best YELLOW, and a change with two other Yellow or ⚪ categories now gets RED and an `[H5]` stop. This is intended: the merge time is unknown, so no read can say the apply will miss peak traffic. Where a request rate is readable, Q3 is `unsure (apply at merge; peak hours HH–HH, live)` and the verdict names the mitigation: merge outside those peak hours. Measured: `simple-alarm-addition` was GREEN on v0.18.0 and is YELLOW on v0.20.0, with category 5 ⚪, although its metrics were read. `helm-config-update` gains an `[H5]` this way (stops 3 → 4): with no metrics backend, health is unknown too. v0.18.0 avoided both only because the operator typed "no incident, not peak".
- **The rest of pre-flight's not-app-facing list gets no dependents and no after-apply metrics.** Not only alarms, dashboards and tags: a backup schedule, human or CI IAM, and a spot / on-demand split skip the dependents and dependencies. Their S2 reads alarms and point-in-time state once and makes no metrics call. A scaling count (a desired count, replicas, a min / max size) is the exception: it gets the dependency check and the after-apply metrics, so a scale-down's own CPU, latency and 5xx are compared after the apply.

## [0.19.0] — 2026-11-10

### Changed

- **pre-flight (standalone): fewer operator stops, no check removed.** Inline mode (called by iac-change-execution) is unchanged.
  - **GATE 1 takes Step 1's open questions.** It asks there for unknown target parts, the delivery model when no pipeline file shows it, which assessor applies, and which output root's sibling record to use. Supplying a missing part is used as given; correcting what was detected shows GATE 1 again.
  - **One prompt for context and live reads (Step 3).** It holds the seven L2 questions, Q8 (where the app source is), and the assessor's questions, minus what GATE 1 already answered (the `-target` / `-refresh=false` question is still asked). It also holds what L1 found that needs you (drift, unintended resources, a public-IP partner allowlist), the incident follow-up printed under Q1, and the numbered L3 read batch with its opt-in. These used to be two or three separate stops.
    - Answers, and approving part of the batch or declining it, apply without a re-show.
    - A target or scope change goes back to GATE 1.
    - An answer that rejects the plan starts again with a new plan.
    - A new or changed read shows only the batch again.
    - A read found later, for example by the app-source scan, still needs its own approval.
  - **GATE 2 stays for YELLOW and RED.** The diagram no longer loops a soft block back to the report. GREEN makes no GATE 2 stop, unless fresh eyes left a disagreement open. A deferred decision ("I'll decide after reading it") writes the record with `Decision: pending`, and hard blocks with `justification: pending`, instead of leaving the run open with no record.
  - **No commit offer.** The run ends with one `Next:` line. It lists committed mitigations, a pending decision, what was not verified, the service-discovery hint when there is no catalog, and a commit hint only when the record is in a tracked `.culiops/` on a non-default branch.
  - **Measured** in simulated dry-runs (canned command output) on `app-impact-iam-narrowing`, an IAM narrowing that the app still depends on: 4 → 3 stops. The baseline ended at an open GATE 2, so a normal acknowledgement there adds the commit offer as a fifth. The after-count was measured twice, on the pre-review and the final text. Both runs met the fixture's MUST list. Counted from the text: `low-risk-cloudwatch-alarm` 4 → 3, or 2 when it reaches GREEN with L3 approved.

- **change-comms: fewer operator stops, no check removed.**
  - **GATE 1 now carries the question batch.** One message shows the sources line, then the questions. The no-records case already worked this way. Correcting a record, service, environment, execution path or message type re-plans the questions and shows GATE 1 again. Answers and a format change are used as given. If there are two or more candidate records, or a record sits only under the other output root, the operator picks one on its own first.
  - **Outcome follow-ups move into the same batch.** Next steps, whether it was rolled back, and, for an abort, what was applied and why, are now conditional items in the batch. They are no longer a second round of questions after a non-success answer.
  - **GATE 2 takes one reply** for all drafts shown together. Some edits are saved and shown without asking again. That needs all of the following: the edit goes in exactly as typed, it adds no redaction row, it changes no Flag (including the impact-vs-Disruption Flag), it needs no line fold, and it touches no fact another draft uses. Any other edit is shown again and confirmed, as before.
  - **One `Next:` line**, in a defined final message, replaces two offers: the heads-up offer when nothing has been applied yet, and the ticket-close offer for after the last phase.
  - **Measured** in a simulated dry-run (the records were built from the fixture README) on `pr-path-happy`, which drafts the heads-up, the result and the ticket-close in one run: 5 → 4 stops. The other fixtures were counted from the text, not run:
    - heads-up only, or result only: 3 → 2
    - result and ticket-close: 3–4 → 2
    - `redaction` (an edit that adds a mask, so the re-show stays): 4 → 3
    - no records: 2 → 2

- **cloud-cost-investigate: two or three operator stops instead of five to seven.** GATE 1a now holds every question that comes before the scoping probe: mode, cloud, time range, catalog or tag key, IaC repo, output root, single or org-wide scope, and whether to read a record found only under the other output root. The IaC repo is no longer asked separately. The scope confirmation (the old GATE 1) is now a Target block at the top of the GATE 2 message, showing the account, payer status, regions, and the active tag keys when attribution runs without a catalog (one more probe call, `ce list-cost-allocation-tags`, about $0.01). No batch query runs before that answer, and org-wide scope runs only on `approve org-wide`. GATE 4 is gone, because the report was already written by then and approving it only committed the file. The skill now writes the report after the same secrets re-check, does not commit it, and ends the run with one `Next:` line. The `Next:` line suggests committing on a non-default branch, or says to keep the file out of the repo when the remote is public. GATE 2 also takes `change regions` and `wrong target` (back to GATE 1a). GATE 3 (drill-down) is unchanged. The ">10 queries" drill-down split now counts rows in the plan table. No check was removed. Measured in a simulated dry-run (canned responses) on `waste-aws-account`: 7 → 3 stops. Counted from the text, not run: `anomaly-aws-bill-spike` → 2, `attribution-aws-orders` → 3.

- **cost-optimize-plan: three operator stops instead of four.** The three gates and every check still run. Only the prompts that wait for you merged, and no check was removed.
  - GATE 1 now asks what used to be asked on its own: the IaC repo path(s) when the first message gives none, the explicit acceptance of a report older than 14 days, and whether to read a sibling record that exists only under the other output root. The message ends with a `Reply with:` line. If the answer leaves one of these open, only that part is asked again. A plain "confirmed" still does not accept a stale report.
  - GATE 2 is unchanged: every verification query, optional row and documentation read is approved in that one batch.
  - GATE 3 still reviews the plan before it is written. The skill no longer asks about committing: on the default branch the plan stays uncommitted and the `Next:` line names it. The commit rule applies only when the output root is the repo's `.culiops/`.
  - The run ends with one `Next:` line.
  - Measured in simulated dry-runs on `happy-path` (the skill played against canned API responses, not a real account): 4 → 3 stops. With the clock moved so the report is 23 days old, the new text stops 3 times; v0.18.0 would stop 5 times (counted from the text, not run).
- **cost-optimize-plan fixtures:** `happy-path` gains the missing classic-ELB mock for the optional target-group sweep (`rightsize-ec2.md` Query 6). Without it, a run that plans the sweep halts on a failed read. The `happy-path` and `missing-catalog` notes describe the IaC repo question as part of GATE 1.

- **runtime-trace: three operator stops instead of eleven.** All seven gates still run. Only the prompts that wait for you merged, and no check was removed.
  - Gate 1 shows the GATE 1a probe batch, and one answer confirms the scope and approves the batch.
  - Gate 3 opens with the verified target, the resolved resource set and the capability matrix, and one answer confirms them and approves the plan. The Step 2b read moved into the probe batch as p8, so it now has an explicit opt-in. Every conditional read (`ce:GetTags`, `RESOURCE_ID`, the CloudTrail name retry, the `us-east-1` role series, the `ListMetrics` existence check) is now a row in the plan and does not run unless the plan was approved with it.
  - Gate 4 runs the sources back to back. Each source's results and the running cost are still printed, and the $0.25, $1.00, over-2×-estimate and API-failure pauses are unchanged, except that `lambda:GetPolicy` `ResourceNotFoundException` no longer stops the run (next item).
  - You review the results with the draft at Gate 5. That answer also approves the Gate 6 write; an answer that asks for changes is not an approval.
  - Measured in a simulated dry-run on `basic-lambda-service` (the skill played against canned API responses, not a real account): 10 → 3 stops. v0.18.0 would have stopped 11 times; the fixture lacked the p7 mock, so CloudWatch was skipped.
- **runtime-trace: `lambda:GetPolicy` `ResourceNotFoundException` is recorded, not treated as a failure.** For a function this run resolved, it reads "no resource policy returned". For a function from an ARN list or catalog it reads "no resource policy returned, or the function no longer exists", with a Gaps line. The AWS API reference says only "The resource specified in the request does not exist", so the "no policy" reading is marked `UNVERIFIED`.
- **runtime-trace: the run ends with one `Next:` line.** For a takeover it starts with handing the profile back to `service-takeover`.
- **runtime-trace fixtures:** `basic-lambda-service` gains the missing p7 `cloudwatch:ListMetrics` probe mock, and the fixture notes, inputs and expected audit trails describe the three stops.

- **service-discovery: three operator stops instead of eleven on the IaC path, four instead of eight on real-discovery,** in a run with no re-shown gate. No check was removed; the commit offer was dropped (see "Both paths").
  - **IaC path.** GATE 1 now also takes three answers that used to be separate questions: the instance pick (each instance is listed with its parameter files), the deployed ref when the repo doesn't show it, and the Step 2V profile/region/context. Naming the profile approves only the identity probe; `skip` declines the cross-check. GATE 2 now shows the inventory, the dependency graph (the old GATE 3), the proposed failure modes (the old Step 4a question), open questions, the probe result and the Step 2V read batch. The batch still runs only on an answer that approves it. An answer that changes a name, row, membership or the profile re-plans the batch and shows GATE 2 again, while answers about edges or failure modes don't. The runbook gate is now GATE 3 and also shows the drift rows.
  - **Real-discovery path.** The documents are parsed first (local reads only), and one gate covers the hints, the switch to real-discovery, and the profile and region for the identity probe. The target-environment check is now the top block of GATE 4a, together with the query approval. No query runs before that answer, and a flagged mismatch must be answered on its own line. GATE 4b also shows the Step 5R enrichment batch, with a cost column; before this change enrichment ran without being shown. It also shows the failure modes. The runbook gate also shows the Step 5R dependency graph and the surprises.
  - **Both paths.** The review-and-commit gate is gone. The skill writes the catalog after the secrets scan, does not commit it, and ends with one `Next:` line. That line covers open questions, drift, caveats, and either committing on a non-default branch or keeping the file out of a public repo.
  - **Measured** in a simulated dry-run (canned responses) on `widgetapi-aws-eks` with Step 2V accepted: 11 → 3 stops. `payments-docs-only` was counted from the text, not run: 8 → 4.

- **sre-investigate: one Deep checkpoint instead of two, no check removed.** Fast mode is unchanged: it stops only at the record diff, plus the conditional cost and time-zone asks.
  - **Checkpoint #1 merged into the checkpoint after Phase 3.** No metered query ran between the two. One message now shows the windows, blast radius, recurrence class, change list and run profile, then the ranked hypotheses with their falsification queries, and asks the three questions together. This replaces the founder decision "Deep mode stops at its two checkpoints" (sre-investigate design spec, 2026-10-28), with the owner's approval.
    - A correction to the window, the sibling set or an identifier a Phase 1–2 query used re-runs those queries, re-ranks and shows the checkpoint again. A service or environment correction restarts from Phase 0 step 4, so wave 0's identity and write-checks run for the new target.
    - A reported change, a profile fix, or adding, dropping or re-ranking hypotheses applies without a re-show. A reported change goes on the Timeline, and hypotheses added this way are listed when the workers are dispatched. A question back is not acceptance.
  - **Deep with no stated onset** starts from the most recent episode in the alarm or alert history and lets the checkpoint confirm the window. It asks up front only when there is no such history.
  - **Time zone asked once.** When `environment.md` has no `timezone` and the user named a zone, the record diff offers to save it (IANA names only).
  - **One `Next:` line** ends the record-diff message: the reply the diff needs, `go deep` after a Fast run that hit its wave cap, the count of open gaps and "To confirm" checks, and the service-discovery hint. It replaces the separate "go deep" offer, the "open items need your input" ending (also removed from `templates/report.md`) and the service-discovery suggestion. The S3 module's purge notice goes above it.
  - **Measured** in simulated dry-runs (canned output) on `n-plus-one-flat-db-p95`: 3 → 2 stops, on both the pre-review and the final text. The fixture's README and operator script follow the single checkpoint.

## [0.18.0] — 2026-11-08

### Changed

- **iac-change-execution: dev, light and full lanes, chosen by a rule from the plan output.** The size of the change does not decide the lane. The dev lane is for a proven dev target: one stop, no pre-flight and no fresh eyes. The light lane is for staging or prod changes that only create or update in place and match a closed allowlist: new alarms, new log metric filters, new or updated dashboards, tags-only updates, longer (or unlimited) log retention, and new Prometheus rules and monitors. Everything else is the full lane. The LLM review may only escalate a change to the full lane (E1–E3, or `plan-confirm` once the plan is read), never downgrade it. You can always force the full lane (E4). An unknown environment tier counts as prod. The rule data is in the new `skills/iac-change-execution/lanes.md`.
- **iac-change-execution: operator stops merged.** Dev has one stop (`[D1]`), light has two (`[A]`, `[B]`) and full has four (`[F1]`–`[F4]`). These are base counts: light is `[A]` plus one `[B]` per environment; full is `[F1]`, `[F2]`, then `[F3]`/`[F4]` per phase and one `[F4]` per environment. The nine hard gates (`[H1]`–`[H9]`) apply in every lane. The checks are the same set in the light and full lanes (self-checks, duplicate check, evidence rules, fresh eyes, plan cross-check), with no check removed; only the prompts that wait for you merged. In the light lane, some live evidence now arrives after `[A]` instead of before the plan. The dev lane skips pre-flight and fresh eyes, as described above. Measured in simulated dry-runs (the skill was played against fixtures with canned command output, not real infrastructure), operator stops went from v0.17.0 to the new skill text:
  - Light, prod alarm create (`simple-alarm-addition`): 15 → 2.
  - Light, staging then prod (`light-lane-staging-prod`): 13 → 3. v0.17.0 applied prod and skipped staging.
  - Dev (`dev-lane`): 14 → 1. With the wrong account: 3 → 1 (`[H1]`).
  - Full (`prod-only-exception`): 15 → 4. Full with a waived `[F3]` (`helm-config-update`): 11 → 3.
  - Full by escalation (`light-escalation-alarm-action`, `light-escalation-tag-abac`): 16 → 5 and 15 → 5. Each is 4 plus one `[H5]`.
  - Full with a parity mismatch (`staging-prod-parity-mismatch`): 22 → 6. v0.17.0 stopped prod only at the last gate; `[H3]` now stops it.
  - Full, two phases (`multi-phase-rds-upgrade`): 25 → 7.
- **pre-flight: inline mode when iac-change-execution calls it.** When the caller passes its block (target, delivery model, evidence, plan hash, lane, answers, live results), pre-flight skips GATE 1 and the questions already asked, and returns a GREEN or YELLOW verdict to the caller's execution stop. A RED verdict keeps GATE 2. Standalone pre-flight behaves as before; its record gains a `Mode:` line.
- **iac-change-execution: staging before prod (`[H7]`).** When the change targets prod and the repo has a staging environment, the change goes to staging first and is delivered per environment. A parity check at prod's plan treats any action staging never exercised as an `[H3]` stop. The only exceptions are no staging environment, a prod-only change with evidence and a written justification, and an incident hotfix; each is recorded.
- **iac-change-execution: waiver.** You may waive only `[F1]` and `[F3]`, and each waiver is recorded. A hard gate is refused with its H-id. Checks are never waived.
- **iac-change-execution: Iron Law reworded.** It now reads:
  ```
  NO COMMIT, PUSH OR APPLY OF CODE THE OPERATOR HAS NOT APPROVED.
  NO APPLY TO STAGING OR PROD WITHOUT PRE-FLIGHT CLEARANCE.
  NO MUTATIONS WITHOUT EXPLICIT APPROVAL. NO LIVE READS AGAINST STAGING, PROD OR AN UNPROVEN TARGET WITHOUT OPT-IN.
  NO PLAN CLAIM WITHOUT EVIDENCE FROM THE CODE AND THE LIVE SYSTEM.
  ```
- **iac-change-execution: GATE 5 and the standalone offers removed.** The run ends with one `Next:` line.

### Known issues

- **A real run takes more stops than the fixtures.** The stop counts above come from simulated dry-runs. In one run against real Terraform and a lab AWS account (one alarm with no actions, direct apply), the skill used 5 stops instead of the predicted 2: one stop without an ID for a dirty working tree, `[A]`, `[H4]` for drift in an unrelated route table (which also moved the change from the light lane to the full lane), `[H5]` and `[F4]`. Pre-flight scored the change RED (soft block). Most of that came from ambiguous rules: elevation for a direct apply, the uncommitted-change trigger in category 3, and a cost lookup with no regional price. Tracked in [#59](https://github.com/culiops/culiops-skills/issues/59) and [#60](https://github.com/culiops/culiops-skills/issues/60).
- **The direct-apply path does not commit the applied code** ([#53](https://github.com/culiops/culiops-skills/issues/53)). This predates this release.

## [0.17.0] — 2026-10-31

### Added

- **sre-investigate: opt-in S3 log module.** Answers "who, which URL, which rule" from CloudFront, ALB and WAF access logs in S3, which the free metrics cannot. Nothing else about the skill changes: it stays read-only and every pull is a leg of a wave like any other.
  - **On and off.** The module is on only when `~/.config/culiops/sre-investigate/logs.env` exists, parses cleanly and defines a dataset (template: `analytics/logs.env.example`). It is off by default. When it is off, the status prints one line and v0.16 behaviour is otherwise unchanged.
  - **Commands.** `logs-status` (module state and tool versions), `logs-inventory` (lists files, sizes and estimated cost for a day range; downloads nothing), `logs-fetch` (a dry run by default; `--yes --run <run-id>` downloads, converts to redacted Parquet and deletes the raw files; `--every N` samples one file in N; `--purge <run-id>` removes a run's data) and `sqlq` (named queries for CloudFront, ALB and WAF, plus a guarded `--sql` for ad-hoc SELECTs).
  - **Caps and override.** Download caps of 200 MiB per fetch, 1024 MiB per run and 2048 MiB per 24 hours, set in `logs.env` and never by environment variables. A slice over a cap is shown as `OVER` and not fetched. The over-cap marker is created by the user only, and it expires after 30 minutes by default (`MARKER_TTL_S`). Every byte that arrived is charged, whether or not verification passes.
  - **Redaction.** Query-string values are masked, including path matrix parameters, nested queries, fragments and userinfo. Client keys become salted hashes, CloudFront cookies are dropped, and WAF logs are read through an explicit column set, so unlisted fields never reach a query.
  - **DuckDB lockdown.** Queries run in an in-memory database with external access off, only the run's data directories allowed and the settings locked, with an output cap. Dot-commands are refused, as are symlinks and hard links under the data directories. A SQL guard in front of it allows one read-only statement and refuses file, network and system functions.
  - **Requirements.** s5cmd 2.2.0 or newer, DuckDB 1.4.0 or newer and AWS CLI v2.9 or newer; `logs-status` checks all three and reports `off` with the reason when one is missing or too old. SSO profiles work: credentials are exported to s5cmd for each download batch.
  - **Formats.** CloudFront standard logs (legacy layout and v2 W3C text), ALB access logs, and WAF logs delivered directly to S3 or through Firehose. CloudFront standard logging v2 in JSON or Parquet output is not supported; the module shows it as a gap.
  - **Verification.** Run live on 2026-10-31 for CloudFront legacy logs and for WAF logs delivered directly to S3. ALB, CloudFront v2 and WAF through Firehose are verified against synthetic logs only. Tested with DuckDB 1.4.5, 1.5.6 and 2.0.0 on Linux; macOS is unverified.
  - **Fixtures.** Two new dry-run scenarios under `tests/fixtures/sre-investigate/`: `s3-module-off` and `s3-module-on-caps`.

### Changed

- **sre-investigate: run directory names are lowercased** (letters, digits and hyphens). Profile keys are unchanged.

## [0.16.0] — 2026-10-30

### Added

- **New skill: `sre-investigate`.** Read-only investigation of a failing, slow or stuck service on AWS and Kubernetes, or an RCA of an incident that already happened. It never changes what it investigates; fixes and "to confirm" checks are written as prose for a human.
  - **Evidence labels.** Every cause and every link in a causal chain is `Confirmed`, `Likely`, `Assumed` or `Ruled out`, and cites the query, file and line, or document behind it. A cause is never labelled higher than the weakest link of its chain, and the summary names that link.
  - **Fast and Deep modes.** Fast is live triage with no checkpoints. Deep is a full RCA with checkpoints after change correlation and after hypothesis ranking. In Deep mode each hypothesis gets its own evidence worker; the main session merges their verdicts and sets the labels.
  - **Waves of commands.** Each wave's commands are shown in full, then run. A metered query over the configured threshold, a query past the run budget and a window wider than its cap always ask first.
  - **Method.** Sizes the impact, classifies recurrence (scheduled, chronic, recurring, sudden) before blaming a deploy, splits changes into old and new, compares parallel deployments of the service (regions, shards, tenants, zones, replicas) first, and writes every hypothesis with a falsification query that runs before any confirming one. Identifiers (log groups, labels, dimensions, job names) are discovered, not guessed, and unverified names are marked as such.
  - **Write-capable credentials.** Phase 0 checks whether the credentials can write. If they can, it prints a warning and continues; if the check is denied, it records "write capability unknown" as a gap.
  - **Backends.** First-class: CloudWatch (metrics, alarms, Logs Insights), Prometheus, Loki, Tempo, X-Ray, Sentry and kubectl. Datadog, New Relic and Elastic APM are mapped with translated queries. Recipes are checked against official documentation. The core AWS CLI reads (identity and write-check, CloudWatch metrics, Logs Insights, ECS, scheduling and CloudTrail listings) also ran live in a read-only run against a sandbox account; each playbook header lists, per backend, what is `verified: live` and what is `docs-only`, and every non-AWS backend is docs-only.
  - **Output.** An RCA report, a ledger with the full query log, and raw pulls under `.culiops/sre-investigate/` (or `$CULIOPS_HOME/<owner>/<repo>/sre-investigate/` when set). Blocked sources (denied access, expired sessions, missing tokens) are recorded as gaps with the exact fix.
  - **Local memory.** Service profiles, lessons and past incidents are kept as local markdown and written only after you approve them. Past incidents are leads for hypotheses, never evidence.
  - **Fixtures.** Dry-run scenarios under `tests/fixtures/sre-investigate/`.

## [0.15.0] — 2026-10-27

### Added

- **All skills:** opt-in `CULIOPS_HOME`. When set, records go to `$CULIOPS_HOME/<owner>/<repo>/<skill-name>/` instead of `.culiops/` in the repo, and skills skip every commit offer. Unset keeps the old behaviour. An unwritable root stops the run; it never falls back into the repo.
- **iac-change-execution: duplicate check in Step 1.** Before planning, the skill searches the whole repo for the change's identifiers (IPs / CIDRs, domains, resource names, ticket and linked-ticket keys), the git history (`--grep`, `-S`) and open branches / PRs. It classifies the change as not done, partly done, already done, in flight or reverted. Already done (confirmed live) stops before planning with no record; in flight and reverted stop and ask; partly done plans only the remainder. New evidence class `git:`.

### Changed

- **iac-change-execution: plan run by the operator or by PR automation.** Step 1 recognises PR-driven plan / apply (Atlantis, Terraform Cloud / Enterprise, Spacelift). Step 4a can print the exact commands for the operator, or use the PR's plan after the PR is opened. Pasted output is `plan:` evidence and feeds the cross-check and plan hash. Truncated output is not accepted, the target is `operator-stated`, the skill never posts plan / apply comments, and pre-flight clears before any apply or merge. The 4a prompt lists `terraform init` when it will run.

### Fixed

- **iac-change-execution: the change branch is created before any code is written.** Step 3 used to write to whatever branch was checked out, and Step 4c branched from that HEAD, so another ticket's commits could leak into the PR. The plan now proposes the branch (fetch, then create from `origin/<default>` or switch to an existing one) for approval at GATE 1, Step 3 switches before writing, and 4c only stages, commits and pushes. Step 1 reads code from `origin/<default>`. Uncommitted unrelated changes stop the run.

## [0.14.0] — 2026-10-27

### Changed

- **iac-change-execution: self-review before every gate.**
  - **Plan self-check (6 items) before GATE 1** and **diff self-check (6 items) before GATE 2.** The diff check covers scope, plan ↔ hunk mapping, conventions against a cited example, silently weakened safety settings (Terraform / AWS and Kubernetes), secrets and formatting. It re-runs after every revision.
  - **Fresh eyes:** a separate reviewer in a fresh context gets the request, plan, evidence and diff, but not the author's conclusions. It runs on every phase except add-only ones that touch no access control, network exposure, DNS, data store, secrets / KMS or lifecycle setting. If unsure, it runs.
  - The record logs both results.
- **iac-change-execution: evidence for decisions, not only facts.**
  - New evidence classes `plan:` and `docs: <URL>` (official documentation read in the session) for how a change behaves. Recalled behaviour is not evidence.
  - Each phase now has a **Disruption** field (none / restart / failover / replace) with evidence, which Step 4a checks against the plan action.
  - Rollback is marked reversible / one-way / irreversible with evidence, or `untested`.
  - Delivery model and environment selection must cite where they were found, else `UNVERIFIED` and the operator is asked.
  - Health checks report before vs after values.
- **iac-change-execution: no assumed pipeline.** The PR path follows the delivery model. When changes are applied by hand, merging applies nothing, and the skill says so. A new record line `Applied: yes — verified / yes — not verified / no — PR open / no — merged, apply pending` states what actually happened. The `Outcome` vocabulary is unchanged, so `change-comms` still works.
- **iac-change-execution: fixes.** The Integration section's pre-flight reuse rule now points to the plan-hash rule in Step 4b. Before this fix it still allowed reuse on a matching commit SHA. The `change-comms` offers no longer assume an "EM" or Jira.

- **All skills: generic, and evidence for every decision** (the audit in #23). Every recommendation, score, tier, verdict and outcome label now names the evidence it rests on. How AWS, Kubernetes or a tool *behaves* needs `plan:`, `live:` or `docs: <URL>` read in the session; recall is `UNVERIFIED` and never decides. No skill assumes one company's roles, chat or ticket tool, or a pipeline that applies on merge.
- **All skills: source order.** The installed tool's own output for the target (`terraform plan`, provider schema, `kubectl explain`, CLI help) comes first, because it matches the versions in use. Official docs for the version in use come next, cited with URL, date and the sentence relied on. Recall comes last.
- **pre-flight.**
  - New evidence classes `docs:`, `catalog:` and `assessor:`. A behaviour claim that makes a score safer needs `docs:` or `live:`, else the category is unknown.
  - The one-way table can raise a score but never clear one, and gains managed-service upgrades (EKS, ElastiCache), namespaces and PVCs.
  - Dependency Green needs code or live evidence; a catalog that lists nothing gives Yellow. Observability Green needs a live check.
  - Fresh eyes runs on every verdict except RED soft block. A reused record re-asks timing and re-checks health at apply time.
  - Timing means someone is on hand at apply time; health works without SLOs; Kubernetes parity in the examples.
- **cost-optimize-plan.**
  - Four playbook statements were wrong against current AWS docs and are fixed: Recycle Bin covers EBS volumes; DynamoDB and Kinesis mode-switch limits; unsupported EC2/RDS downtime figures removed.
  - Constraint 16: behaviour claims in playbooks are leads until confirmed by `docs:` or live.
  - `Realizable` is covered / not covered / unknown, and totals and ranking count only realizable rows.
  - A delete with unknown dependencies, blast radius or reversibility goes to 🔴 (`dependency-unknown`). Operator say-so no longer clears owner confirmation for Elastic IP and load-balancer deletes.
  - Kubernetes workload / PVC remediation is stated as not supported yet (no playbook; listed for manual review; #6).
- **cloud-cost-investigate.**
  - Payer detection fails closed: an `AccessDenied` is no longer read as "not the payer".
  - Anomaly drivers get a tie test (amount, timing, cause): `confirmed` / `probable` / `candidate` / `unexplained`. `expected` needs a cited plan or pattern.
  - Confidence labels have floors; `operator-stated` and `UNVERIFIED` cap at `low`. `Realizable` has three states and totals sum per rate basis.
  - Tag keys are the team's own and checked for activation date. The IaC repo can be a local checkout or `gh`.
  - Kubernetes: idle cost is shown, request savings count only with node reduction. The anomaly path, extra sweeps and owner mapping say "not supported yet".
- **runtime-trace.** SQS dead-letter status comes from `sqs:ListDeadLetterSourceQueues` (new IAM action). Unknown payer status is treated as payer. Notable change events show "N shown of M"; an empty CloudTrail result reads "none found by this lookup". Wiring is permitted, not observed. `runtime-profile-schema: 2` is unchanged.
- **service-discovery.** A stack is no longer assumed to be one service: membership is asked when more than one name prefix shows or membership cannot be proven. The catalog stamps the deployed ref and working-tree state. Runbook blast radius needs `docs:` plus code, else `UNVERIFIED`. `critical-path: unknown` replaces a default. Declared vs observed envelopes. Argo CD owner key corrected.
- **service-takeover.**
  - Kubernetes checks apply to any cluster, not only EKS. Intake takes the delivery model, kube context / namespace, and "no outgoing respondent".
  - Any `✗` or `✗ conflict` makes the verdict `not-ready`. `N/A` needs a cited record; the restore test (item 24) needs a restore record; an override needs the artifact that resolves the item. The verdict states "evidence as of".
  - Readiness baseline `template-version` is now 3.
- **change-comms: tool- and org-agnostic** (#21).
  - The description and triggers name the message kinds (heads-up, result, ticket-closing comment) and the audience (service owners, reviewers, on-call, a manager). Google Chat, Slack and Jira are examples, not the scope.
  - The draft is plain text by default. Formatting notes for Google Chat, Slack, Microsoft Teams, Jira, Linear and GitHub / GitLab are optional. Naming Google Chat, Slack or Jira gives the same output as before.
  - Reads the `Applied:` record line from `iac-change-execution`. `Outcome:` values are unchanged.
  - Claims trace to the record: impact is shown beside the plan's Disruption entry, the rollback line keeps its one-way / untested label, a clean re-plan is never written as "healthy". Kubernetes credentials are redacted.
- **iac-change-execution.** Reusing a pre-flight record re-asks timing and re-runs the health checks at apply time, matching pre-flight's reuse contract.

- **Repo renamed from `culiops-agent` to `culiops-skills`.** The plugin and marketplace are still named `culiops`, so skill names (`culiops:pre-flight` and the rest) and existing installs are unaffected. GitHub redirects the old URL.

- **README rewritten** for scanning: one skills table (when to use, what you get, whether it changes anything), how the skills fit together, and how they behave.

### Breaking

- **service-takeover:** verdicts are stricter. Takeovers that were `partial` with an alerting or dependency conflict are now `not-ready`. Baseline `template-version` 3.
- **cost-optimize-plan:** deletes with unknown dependencies move from 🟡 to 🔴.
- **change-comms:** the default output is plain text, not Google Chat. Name the tool to get its format.

## [0.13.0] — 2026-10-26

### Added

- **pre-flight: category 11, Application compatibility.** A change can be valid on the infrastructure side and still break the application. The usual cases are removing an IAM action the app still calls, renaming an env var or config key the app still reads, and changing an endpoint, port, engine version or limit the app depends on.
  - **Reading the source.** When category 11 is triggered, pre-flight asks where the application source is (Q8), reads it at the deployed commit SHA, looks for uses of the old contract, and records how each use fails: crash, request error, retry, logged-and-ignored or default fallback.
  - **Silent failures.** When a failure is swallowed, or the health check doesn't exercise the broken path, the report says that health, error-rate and alarm signals will stay green after apply. A Green on resource health never clears category 11.
  - **Trigger is fail-closed.** Category 11 triggers on any change to a resource the app runs on, is reached through, or calls. Only attributes on a short not-app-facing list skip it: tags, dashboards, logs, backup schedules, scaling counts, IAM for humans and CI, purchase options, and alarms whose actions only notify. An alarm counts as notify-only when every SNS subscription protocol, checked live (protocols only, never endpoints), is `email`, `email-json` or `sms`. An alarm that scales, stops or reboots EC2, runs SSM automation, or reaches a Lambda, SQS or HTTP subscriber changes the system, so it is app-facing. If the protocols weren't checked, it is treated as app-facing. The table of common app-facing changes includes CDN, edge and routing (CloudFront behaviors and policies, ALB rules, API Gateway, WAF, Ingress). It is a set of examples, not the trigger list.
  - **Scoring.** Red is a soft block. A cookie-dependent response cached under a cookie-less key is also scored on security posture.
  - **Evidence.** New tag `app:<repo>@<sha>:<path:line>`.
- **Two equal ways to read the source** (`examples/app-source.md`):
  - A **local checkout**, through `git rev-parse`, `git grep <ref>` and `git show`. Nothing is fetched or checked out in the operator's tree.
  - **GitHub through `gh`**: commit → tree → raw contents at the pinned SHA. Choosing `gh` approves only those `GET` reads. The least-privilege token is Contents: read + Metadata: read.
  - Code search is never used as evidence of "no use", because it covers the default branch only. Nothing is ever cloned into the target repo, and app code is never run.
- **Live checks for category 11** (`examples/aws.md`): role last-accessed, `simulate-principal-policy` / `simulate-custom-policy`, and send / publish activity on the resource. New CloudFront checks cover behaviors, the cache-policy key and TTLs, the origin request policy, and metrics.
- **pre-flight Step 5b, verify before presenting.** Before the operator sees the report:
  - The cited source of each Red, each Green on categories 2 / 9 / 10 / 11, each hard-block condition and each mitigation premise is re-opened and checked.
  - Code, plan and live evidence win over catalog notes, comments and operator statements.
  - The verdict arithmetic is written out.
  - When the verdict is GREEN or a hard block fired, a separate reviewer in a fresh context scores the evidence without seeing the first scores. Disagreements are settled or shown to the operator.
  - Every record has a `## Verification` section with a "Not verified" list.
- **Fixtures** `tests/fixtures/pre-flight/app-impact-cdn-cache` (a cache behavior over per-user routes, plus a stale catalog note), `app-impact-iam-narrowing` (a removed SQS permission the app still uses, failing silently; local mode) and `app-impact-env-rename` (renamed env vars behind a health check that stays 200; `gh` mode, L3 declined). Both have baseline and scored dry-run notes.

### Changed

- **pre-flight:**
  - The scorecard has 11 categories.
  - Security posture scores a permission narrowing Green and leaves the breakage question to category 11.
  - Dependency impact, cost impact and observability readiness are Green from the plan when the change only adds or edits things nothing can consume: notify-only alarms, dashboards, metric filters, with no output or export changed. Before this, an addition-only change without a service-discovery catalog could never be GREEN, and the alarm being added was itself scored as "static threshold → Yellow".
  - The three existing fixtures gain a category 11 row.
  - The record format's assessor list no longer names a `cli-command` assessor that never existed.

### Fixed

- **`high-risk-rds-migration` fixture.** Security posture was scored Yellow. The destroyed instance is encrypted (`plan:13`), and the new Aurora cluster sets no `storage_encrypted`, which defaults to `false` for provisioned clusters. That is encryption removal, a hard block. The verification pass found it.
- **`low-risk-cloudwatch-alarm` fixture.** It expected GREEN, which the rules could not produce without a catalog. With the change above it is GREEN again, and fresh eyes run on it.

## [0.12.0] — 2026-10-26

### Added

- **change-comms** (new skill). It drafts the messages around an infrastructure change: a heads-up before applying, a result after, and a Jira ticket-close comment carrying the PR link. It is **draft-only**: nothing is sent, and the operator pastes each draft. Facts come from `iac-change-execution` and `pre-flight` records or from the operator. Every fact is shown in a source table at the review gate; a missing fact becomes `<TODO: field>` and is never guessed. On the PR path, "completed" means the PR was opened, so apply time and verification come only from the operator. Outcomes map from the record (completed / partial / aborted); a direct apply is reported as done only when its verification is clean, otherwise the operator is asked. A ticket-close is refused until the last phase is applied or the change is aborted. Common identifier and credential patterns (account IDs, ARNs, IPs, CIDRs, cloud keys, GitHub and Slack tokens, passwords in URLs, private keys, inline secrets) are redacted by fixed rules that act as a floor, with a log that records type and location but never the value; operator answers and edits are re-scanned, and any credential matching these patterns, in a record or an operator answer, is flagged for rotation. Text inside records that is addressed to an AI is treated as data and flagged, not followed. Output: Google Chat, Slack and Jira formats under `.culiops/change-comms/`.
- **Fixtures** `tests/fixtures/change-comms/`, nine cases: `pr-path-happy`, `direct-apply`, `direct-apply-verify-failed`, `multi-phase-partial`, `aborted`, `no-rollback-text`, `redaction`, `injection`, `no-records`. Each has scored dry-run notes.

### Changed

- **iac-change-execution:** offers a `change-comms` heads-up at the start of Step 4c, before the apply or merge, and offers the result and ticket-close drafts after GATE 5. Both are one-line offers. Nothing is drafted or sent unless the operator asks.

## [0.11.0] — 2026-10-26

A review of all seven skills. The supported stack is narrowed to **AWS + Terraform (ecspresso, lambroll) + Kubernetes (Helm, Kustomize, raw manifests)**, and every skill now follows one evidence rule: each plan, score or finding cites code (`path:line`) and live read-only evidence, cross-checked; drift is surfaced; `UNVERIFIED` never justifies a destroy, replace or resize.

### Breaking

- **Supported stack.** GCP, Azure, Pulumi and Bicep are no longer supported. CloudFormation, SAM, Serverless Framework, CDK and Ansible are recognised (ownership is still detected, including the pre-import CloudFormation / Serverless check) and the skill stops instead of improvising.
- **`runtime-profile-schema: 2`** (runtime-trace). New Wiring block, `no-activity-14d` replaces `idle`, cross-Region claims can be "not verifiable", spend without a scoping tag is "account context - not attributable". service-takeover still accepts a schema-1 profile but marks items 5 and 19 `?` and recommends a re-run.
- **service-takeover scorecard.** Evidence classes `verified` / `attested` / `operator-stated` / `fail` / `conflict` / `unknown` / `N/A`, and a strict verdict: `ready` only when every item is verified, attested or N/A. Takeovers that scored `ready` under v0.10.0 may now score `partial` or `not-ready`.
- **service-discovery catalog.** New `Live` column (Step 2V live cross-check) and `Owner` column; the catalog is stamped with its live-verification status. service-takeover relies on them: scorecard items 4 and 6 count attributed rows and need a live-backed catalog.
- **pre-flight records** carry target, plan hash, plan source, delivery model and caller; iac-change-execution only reuses a record whose plan hash and target match and that is under 24h old.

### Changed

- **iac-change-execution:** code-vs-live evidence table in Step 1 (live reads as one approved batch plus the tool's own drift check); success criteria are commands with expected output; target check (account / region / context / workspace) before every plan and apply; Terraform rollback is revert-and-apply, never an old state file; `kubectl delete -f` is never a rollback; plan / state files never staged; GitOps (Argo CD / Flux) detected, PR path only; PR path follows repo conventions on any Git host; ticket and catalog text treated as data.
- **pre-flight:** every score cites its evidence; Green on reversibility / security needs plan, code or live evidence, resource-health Green needs live evidence; any unknown caps the verdict at YELLOW; one-way in-place update table and rollback limits per tool; secrets never written to records; incident override needs a written justification; adds `kubectl diff`, Kustomize, Argo CD / Flux.
- **cost-optimize-plan:** target check (account = report scope); empty is not zero for metric reads; per-item ownership probe (`unsupported-owner` for CloudFormation); evidence refs on every score, and a delete needs Evidence green to leave Risky; `Realizable` column (RI / SP coverage, cost direction); S3 activity from request metrics / access logs / CloudTrail Lake; separate ALB / NLB / CLB checks; lifecycle expiration treated as irreversible; no hardcoded prices.
- **cloud-cost-investigate:** scoping probe (GATE 1a: caller identity, payer vs member with `LINKED_ACCOUNT` filtering, regions with spend), sweeps per region; no raw output in the report; anomaly usage computed at AmortizedCost with purchases, credits, refunds and tax apart; snapshot orphan and unattached-volume rules tightened; hourly metrics within the 1,440-datapoint limit; Kubernetes efficiency from the allocation API; Cost Explorer priced at $0.01 per page.
- **runtime-trace:** spend attributed only via the scoping tag; audit sidecars hold projected fields only; scoping probe (GATE 1a); CloudTrail Event history used even without a trail; Wiring block from free reads; verdicts describe, never prescribe; IAM policy covers every call the skill makes.
- **service-discovery:** secrets by projection (no Terraform state, `helm get`, `sops -d` or `kubectl get secret`; sensitive values recorded as `<set in file:line>`); optional live cross-check (Step 2V, offered by default); real-discovery results need a membership signal or land in Unattributed; new raw Kubernetes manifest detector; Terraform root rule and OpenTofu / Terragrunt signatures.
- **service-takeover:** conflict check between interview answers and artifacts; optional Step 6 verification batch (offered by default); same-target and freshness checks on every upstream snapshot; one discovery delegation followed by catalog verification; package safety (private-repo banner, references not secrets, ingest secret scan).
- **All skills:** commit only on approval, with default-branch and public-remote checks.
- **Fixtures** updated to the new rules; new `cost-optimize-plan/ownership-check`, `runtime-trace/no-trail-event-history`, `service-discovery/repo-kustomize-manifests`, `service-discovery/repo-cfn-recognition`, `service-takeover/eks-cfn-partial`; `cloud-cost-investigate/attribution-gcp-orders` ported to `attribution-aws-orders`.

### Removed

Everything below is kept at tag [`archive/multi-cloud-v0.10.0`](https://github.com/culiops/culiops-skills/tree/archive/multi-cloud-v0.10.0).

- GCP and Azure examples: `skills/{cloud-cost-investigate,iac-change-execution,pre-flight,service-discovery}/examples/{gcp,azure}.md`.
- GCP and Azure cloud-discovery templates: `skills/service-discovery/cloud-discovery/{gcp,azure}.md`.
- Pulumi and Bicep detectors: `skills/service-discovery/tool-detectors/{pulumi,bicep}.md`; Pulumi / Bicep / CloudFormation handling in pre-flight and iac-change-execution authoring.
- Fixtures: `service-discovery/widgetapi-azure-aks`, `service-discovery/orders-diagrams-only` (its Mermaid / no-region cases ported), `cloud-cost-investigate/attribution-gcp-orders` (ported to AWS), `runtime-trace/cloudtrail-disabled` (replaced by `no-trail-event-history`).

## [0.10.0] — 2026-07-09

### Cost skills — field principles

Field lessons from a real cost-optimization engagement on a staging environment, folded into the existing Principle framework across the four cost skills.

- **Principle 3 (all cost skills): scale the verification window to the action's destructiveness.** idle→resize needs ≥30d, idle→delete 60–180d, at hourly granularity, inspecting the temporal distribution (a single historical burst ≠ steady low use). Replaces the flat 14-day default — the waste sweep is now 30d and delete-candidates pull 60–180d at drill-down; all AWS playbook evidence windows re-tiered accordingly.
- **Principle 4 (all cost skills): cost from the bill, attribute to the metered dimension.** Bill-derived effective rates over list price (new `bill-derived` label); attribute cost to what is actually metered, not the trigger; classify recurring vs residual/self-clearing charges (don't chase a self-clearing line).
- **Principle 1 sharpened:** a delete requires two independent signals — activity=none AND attachment-understood; neither substitutes for the other.
- **Principle 2 extended:** model the transition cost of a mode/tier change, not just the endpoints (a switch can raise cost before it pays off).
- **cost-optimize-plan:** new **🔵 Requires owner confirmation** tier (with a dev-note artifact) for idle-ambiguous resources — streams, caches, idle LBs, scheduled pipelines — where metrics prove no traffic but only an owner can confirm decommissioned vs paused/seasonal; upstream report-freshness gate; mandatory load-balancer dependency checks (Route53 aliases + listeners + target health, not RequestCount alone); mechanical execution-limit surfacing (e.g. Kinesis `UpdateShardCount` staged halving).
- **cloud-cost-investigate:** database rightsize now checks the binding constraint (freeable memory, connections), not CPU by default.
- **iac-change-execution:** mandatory pre-import resource-ownership check (guards the CloudFormation/Serverless dual-ownership drift trap); delete playbooks enumerate the full resource bundle (NAT→EIP+route, LB→listeners/target-groups/DNS); documented `ignore_changes = all` import-to-manage-legacy pattern.
- **pre-flight:** EIP/IP-release external-allowlist check-item (irreversible if a partner firewall allowlists the address); "0 errors" is not "healthy/unused".
- **Fixtures:** new `cost-optimize-plan/window-and-tier-check` (Principle 3 window flip + 🔵 tier + dev-note); extended `cloud-cost-investigate/waste-aws-account` (binding constraint, residual charge, bill-derived rate).

## [0.9.0] — 2026-05-29

### Added

- **Two cross-cutting principles codified in both cost skills** — surfaced from real-case use of `cost-optimize-plan` after v0.8 shipped. Both principles override naive triage shortcuts that pass casual review but produce wrong recommendations.
  - **Principle 1: Verify activity, not attachment.** Evidence of no-use measures *work happening on a resource* (throughput, request / invocation / transaction counts) — never the resources, consumers, policies, or routes configured against it (attachment). Attachment answers "what breaks if I remove this," not "is this in use." Includes the inverse rule (a resource being unattached is not automatic evidence of no-use unless the resource type has no activity dimension — unattached EBS / EIP / orphaned snapshots are exempt). Discounts keep-alive noise (heartbeats, health checks, warm-up probes, provisioned-concurrency pings) by identifying uniform / periodic / workload-independent cadence.
  - **Principle 2: Verify the cost-change direction.** Every savings claim involving a pricing-mode or tier change (provisioned ↔ on-demand, reserved ↔ on-demand, hot ↔ cold tier) must compute the delta from observed throughput × real pricing for both modes. The cheaper mode flips with workload shape — steady → provisioned, spiky / low-baseline → on-demand. Bare "switch mode to save" claims are rejected.
- **`cost-optimize-plan` SKILL.md additions:**
  - New `## Triage Model` → `### Guiding principles` subsection above Dimension 1, carrying both principles with their rules and rationalization stoppers. Dimension references made explicit (Activity → D3 input; Attachment → D2 + D4 input).
- **`cost-optimize-plan` AWS playbook coverage expanded from 9 to 15:**
  - `delete-nat-gateway.md`: activity = `BytesOutToDestination` / `BytesInFromDestination` 14d; ladder fallback names VPC endpoints for AWS-service-destined traffic.
  - `delete-lambda.md`: activity = 30d `Invocations` (subtract `ProvisionedConcurrencyInvocations` keep-warm noise); event source mappings + EventBridge rules scored as attachment (D2). Ladder fallback: memory rightsize.
  - `rightsize-dynamodb.md`: full Principle 2 cost-direction computation required for any provisioned ↔ on-demand mode-switch claim (one switch per 24h); throttles → 🚫 trigger. GSI capacities scored independently.
  - `rightsize-eks-nodegroup.md`: activity = node CPU/memory + scheduled pod requests (Container Insights + kubectl); subtract daemonset baseline before judging idle. Spot conversion noted as reliability tradeoff (not Principle 2 territory).
  - `delete-kinesis-stream.md`: aggressive ladder push — deregister EFO consumers → shard reduce → retention reduce → mode switch (Principle 2 math) → delete. Registered EFO consumers + Lambda mappings + Firehose sources scored as attachment.
  - `rightsize-kinesis-stream.md`: three composable levers (shard-count reduce / retention reduce / mode switch). Per-lever reversibility classification (lever-b retention reduction is 🔴 because records older than new period are immediately deleted). Full Principle 2 cost-direction math for lever-c.
- **`cloud-cost-investigate` SKILL.md additions:**
  - New `## Guiding principles` section between `## Iron Law` and `## Constraints` carrying both principles with rules + rationalization stoppers.
  - Step 2B utilization metrics promoted from *Optional* to **Required (not optional)** for any rightsize / idle-resource candidate whose resource type has an activity dimension. Unattached EBS / EIP / orphaned snapshots explicitly exempted (no activity dimension).
  - Step 4B waste analysis: two new rules cap candidates at `confidence: low` and label `activity-unverified` (Principle 1) or `direction-unverified` (Principle 2) when those checks are missing. Operator can promote via GATE 3 drill-down.
  - Rationalization Prevention table extended with three rows: "nothing attached → waste" (and inverse "attached → in use"); "heartbeat traffic → in use" (keep-alive noise); "switching mode → cheaper" (assumed cost direction).
- **`cloud-cost-investigate` AWS examples extended:**
  - 5 new resource-state sweep patterns in Step 2B: NAT Gateway, Lambda functions, DynamoDB tables, EKS managed nodegroups, Kinesis Data Streams. Each pattern explicitly labels attachment vs activity per Principle 1.
  - "Optional — utilization metrics" renamed to "Utilization metrics (required for activity verification)" matching the SKILL.md promotion. 5 new activity query examples added (one per new resource type) with throttle / keep-alive carve-outs inline.
  - Trailing Principle 2 reminder for DynamoDB and Kinesis mode-switch math (fetch live pricing via `aws pricing get-products`).
- **`tests/fixtures/cost-optimize-plan/principles-check/`**: new 2-item fixture exercising both principles end-to-end. Item #1: Lambda function with 2 attached EventBridge rules but zero 30d invocations → 🟡 Coordinated (Principle 1 prevented incorrect 🚫). Item #2: DynamoDB mode-switch claim with `direction-unverified` upstream label → 🚫 Do not act with recomputed cost-direction math visible in the plan. Validates the new playbooks (`delete-lambda.md`, `rightsize-dynamodb.md`) and both principle disciplines.

### Changed

- **`cost-optimize-plan` v1 scope:** playbook count `9 → 15` (9 delete + 5 rightsize + 1 lifecycle). v1.1+ deferred line for AWS collapsed to a generic "additional resource types added on demand" — every previously-named AWS deferral (NAT Gateway, Lambda, DynamoDB, EKS nodegroup, Kinesis) is now shipped.
- **`tests/fixtures/cost-optimize-plan/no-playbook/`**: swapped the no-playbook scenario from Lambda delete (now covered by `delete-lambda.md`) to Aurora cluster delete (still uncovered in v1). Same scenario shape — single-item upstream report routed to ❔ Manual review with a populated reason column containing a manual-verification checklist (90d activity, Secrets Manager / SSM endpoint references, replicas + Global Database, final-snapshot guidance). History note added so future contributors know why the resource type was swapped.

### Deferred to v1.1+

- GCP / Azure / Kubernetes playbooks (unchanged from v0.8).
- Bulk-execute mode for 🟢 fast wins; plan re-run / dedupe against prior actions; cross-cloud reports (unchanged from v0.8).
- AWS additional resource types beyond the 15 in v1 — added on demand from real-case use, same as the v1 set.

## [0.8.0] — 2026-05-28

### Added

- **`cost-optimize-plan`** skill — read-only triage layer that turns a `cloud-cost-investigate` report into a tiered, verified execution plan. Per-(cloud, action, resource-type) playbooks define verification queries; four-dimension triage (reversibility, blast radius, evidence of no-use, dependency footprint) assigns each item to 🟢 Fast win / 🟡 Coordinated / 🔴 Risky / 🚫 Do not act tiers, plus ❔ Manual review for uncovered types. Sits between `cloud-cost-investigate` (input) and `iac-change-execution` (downstream); no automation handoff — operator drives.
  - `skills/cost-optimize-plan/SKILL.md`: 3-gate workflow (scope → verification batch → plan review), Iron Law (no mutations / no tier without evidence / no execution handoff), 10 constraints, output format with five tier sections, model routing (Opus at Step 4 where judgment matters; haiku/sonnet elsewhere).
  - `skills/cost-optimize-plan/examples/aws.md`: AWS preamble — CLI versions, baseline read-only IAM (`ReadOnlyAccess`), API costs to itemize at GATE 2, throttling notes.
  - `skills/cost-optimize-plan/examples/aws/`: 9 v1 playbooks — `delete-unattached-ebs`, `delete-orphaned-snapshot`, `delete-idle-elastic-ip`, `delete-idle-ec2`, `delete-s3-bucket`, `delete-unused-load-balancer`, `rightsize-ec2`, `rightsize-rds`, `lifecycle-s3`. Each playbook hard-codes its reversibility and blast-radius defaults (not LLM-inferred).
  - `tests/fixtures/cost-optimize-plan/`: 5 fixtures — `happy-path` (3 tiers exercised), `verification-fail` (🚫 triggered by CloudTrail evidence), `no-playbook` (Lambda → ❔ manual review), `missing-catalog` (Dimension 4 ⚪ → 🟡 conservative per tier-rule disambiguation), `query-failure` (IAM denial mid-batch → skill abort with no partial plan committed).
- Integration with existing skills: consumes `cloud-cost-investigate` reports as primary input; optionally consumes `service-discovery` catalogs for Dimension 4 (dependency footprint). Does not invoke pre-flight directly (no IaC diff at this point); per-item evidence vocabulary (Reversibility / Blast Radius / Dependencies) is designed to map onto pre-flight categories #2 / #1 / #4 for downstream re-use. Does not feed `iac-change-execution` automatically — operator opens execution skill manually with plan path + item #.

### Deferred to v1.1+

- GCP / Azure / Kubernetes playbooks.
- AWS NAT Gateway, Lambda delete, DynamoDB rightsize, EKS nodegroup playbooks.
- Bulk-execute mode for 🟢 fast wins; plan re-run / dedupe against prior actions; cross-cloud reports.

## [0.7.1] — 2026-05-13

### Changed

- **runtime-trace SKILL.md polish from v0.7.0 live smoke test.** No functional regressions; three documentation heuristics added to make real-world findings more actionable:
  - **Cost Explorer (Section 2a) — tag-allocation heuristic:** when a tag-filtered query returns $0.00 spend but matching resources exist, the skill now surfaces a TL;DR alert recommending Billing-console activation of the tag as a cost-allocation tag, rather than silently treating the zero as a real attribution.
  - **CloudTrail (Section 2b) — ResourceName filter format note:** clarifies that `LookupAttributes` requires the simple resource name (e.g., `paymentservice`), not the cluster-prefixed composite (e.g., `culishop-lab-paymentservice`). Smoke test surfaced this as the difference between "0 events" and "7 events" on the same resource.
  - **CloudWatch (Section 2c) — coverage heuristic:** when a metric returns fewer than 50% of expected datapoints, the skill now surfaces a Gap distinguishing intermittent operation from partial Container Insights configuration.
- **runtime-trace Testing section** — added a note that JSON sidecar emission (Gate 6) is verified by fixture but not yet exercised in a fully agent-driven live invocation; flag for next end-to-end run.

## [0.7.0] — 2026-05-13

### Added

- **service-takeover skill** — orchestrator that guides an operator through the structured handoff of an AWS service from another team. Eight gates: intake, information audit, diagram extraction (delegates to `service-discovery`), live resource discovery (delegates to `service-discovery`), runtime profile (delegates to `runtime-trace`), outgoing-team interview (doc-driven async, 11 sections), readiness scorecard (PRR-style, 25 items, evidence-backed), handoff package assembly. Resumable across multi-day takeover sessions via a state file. Information-audit gate (1.5) prevents blind sibling invocation by inventorying what we have and proposing cheapest action per gap. Standards-grounded — explicit References block citing SRE book (Ch. 32 PRR + Ch. 6 golden signals), Working Effectively with Legacy Code, Seeking SRE, DevOps Handbook, Accelerate (DORA), AWS Well-Architected (OE pillar), ITIL 4 Service Transition. Five fixtures cover positive (happy-path) + negative paths (partial-interview, existing-stale-catalog, runtime-trace-skipped, interactive-resume).
- **runtime-trace skill** — produces a self-contained AWS runtime profile of a service by querying Cost Explorer (spend), CloudTrail LookupEvents (control-plane events, 90d), CloudWatch GetMetricData (activity baselines, targeted, 200-metric cap), and Resource Explorer (cross-region inventory). Six-gate workflow, $1.00 hard cost cap, $0.25 soft warning, every claim traceable to an API call with JSON sidecars for full reproducibility. Useful for service takeovers (no docs, no IaC), drift checks, post-incident retrospectives, and pre-cost-optimization baselining. Five fixtures cover positive paths (basic / multi-region drift) and negative paths (CloudTrail disabled / Resource Explorer missing / cost-cap exceeded).

## [0.6.0] — 2026-05-12

### Added

- **`cloud-cost-investigate`** skill — read-only cloud cost investigation in three modes (anomaly, waste, attribution) producing a `.culiops/cloud-cost-investigate/` report with prioritized remediation list and source-labelled savings estimates.
  - `skills/cloud-cost-investigate/SKILL.md`: core framework with Iron Law (no mutations / per-batch query approval / source-labelled savings), 5-step gated workflow with mode-specific middle, 4 human gates, 10 constraints, output format.
  - `skills/cloud-cost-investigate/examples/{aws,gcp,azure,kubernetes}.md`: read-only command templates per cloud/platform covering each workflow step. AWS Cost Explorer per-call charges itemized; Compute Optimizer / GCP Recommender / Azure Advisor / OpenCost integration documented.
  - Integration with existing skills: optionally consumes `service-discovery` catalogs; required catalog (or operator-confirmed tag convention) for attribution mode. Does not invoke pre-flight (read-only). Does not feed iac-change-execution automatically.
- `tests/fixtures/cloud-cost-investigate/`: three fixtures — `anomaly-aws-bill-spike` (AWS, anomaly mode, untagged ML compute fleet drives bill spike), `waste-aws-account` (AWS, waste mode, CO + resource-state + utilization with dedup), `attribution-gcp-orders` (GCP, attribution mode, catalog consumption + untraced/context flagging) — each with a recorded dry-run.
- `service-discovery`, `pre-flight`: `## Model Routing` section in each SKILL.md — maps workflow steps to model tiers (opus / sonnet / orchestrator) with input/output contracts and rationale per step. Enables the orchestrating model to route mechanical steps to cheaper/faster models while keeping safety-critical analysis on opus.

## [0.5.0] — 2026-04-24

### Added

- **`service-discovery`: real-infrastructure discovery path** — extends the skill to work when a directory has documentation and diagrams but no IaC. Activates automatically when Step 1 finds no IaC file signatures but detects document/diagram files.
  - **Detection routing**: Step 1 now falls back to document/diagram detection when no IaC is found, automatically routing to the real-discovery workflow (Steps 2R–6R). Hybrid directories (IaC + documents) take the IaC path.
  - **Document detectors** (`skills/service-discovery/doc-detectors/`): 5 shipped detectors — Draw.io (structured XML), Mermaid (structured text), PlantUML (structured text), Markdown/text (keyword extraction), Image (Claude vision). Data-only extensibility: add a new format by dropping a `.md` file.
  - **Cloud discovery templates** (`skills/service-discovery/cloud-discovery/`): 4 shipped templates — AWS (Resource Groups Tagging API, AWS Config), GCP (Cloud Asset Inventory), Azure (Resource Graph), Kubernetes (kubectl label selectors). Data-only extensibility: add a new provider by dropping a `.md` file.
  - **Converging discovery** (Step 4R): document-extracted hints and gated broad cloud queries merge into a single resource list with confidence flags (`undocumented` for cloud-only, `documented-not-found` for docs-only).
  - **Same catalog output**: real-discovery produces identical `.culiops/service-discovery/<service>.md` catalogs, with additional source metadata and confidence flags.
  - **6 operator gates**: one more than the IaC path (broad query approval at 4a). All read-only.
  - **Iron Law extension**: NO WRITE API CALLS. EVER.
  - **Model routing**: 13-row table for real-discovery steps (vision on Opus, mechanical parsing on Sonnet, gates on Orchestrator).
- `tests/fixtures/service-discovery/`: two new fixtures — `payments-docs-only` (AWS, docs + structured diagram + image, exercises all confidence flag outcomes), `orders-diagrams-only` (GCP, Mermaid diagram only, exercises diagrams-without-text scenario) — each with a recorded dry-run.

## [0.4.0] — 2026-04-24

### Added

- **`iac-change-execution`** skill — execute infrastructure changes safely with a 5-step gated workflow (research, plan, implement, execute, verify). First culiops skill that writes to infrastructure.
  - `skills/iac-change-execution/SKILL.md`: core framework with Iron Law, 8 constraints, 5 workflow steps with 5 human gates, multi-phase change support with per-phase gates, two execution paths (PR default / direct apply escape hatch), pre-flight embedded as risk gate, output format for execution records.
  - `skills/iac-change-execution/examples/{aws,gcp,azure,kubernetes}.md`: CLI templates covering research queries (Step 1), verification checks (Step 5), and mutation/apply commands (Step 4) per cloud/platform. Mutation commands flagged with blast radius and elevated permissions.
- Integration with existing skills: consumes service-discovery catalogs for research, invokes pre-flight as embedded risk gate before execution, reuses recent pre-flight records when applicable.
- `tests/fixtures/iac-change-execution/`: three fixtures — `simple-alarm-addition` (single-phase, PR path, Terraform), `multi-phase-rds-upgrade` (multi-phase, direct apply, catalog consumption), `helm-config-update` (Helm, catalog + pre-flight record reuse) — each with a recorded dry-run.

## [0.3.0] — 2026-04-23

### Added

- `pre-flight` skill — 10-category risk assessment framework for evaluating production actions before execution. Produces a go/no-go risk report with per-category scoring, hard/soft block gates, and actionable mitigations.
  - `skills/pre-flight/SKILL.md`: core framework with Iron Law, 10 risk categories, 3-layer context model (L1 static / L2 human / L3 live), traffic-light scoring, multi-Yellow escalation, 7-step gated workflow, and output format.
  - `skills/pre-flight/assessors/README.md`: extensible assessor template (same pattern as tool-detectors).
  - `skills/pre-flight/assessors/iac-change.md`: v1 assessor for Terraform, Helm, Pulumi, CloudFormation, Bicep, ecspresso, lambroll plan/diff outputs.
  - `skills/pre-flight/examples/{aws,gcp,azure,kubernetes}.md`: L3 live health-check query templates per cloud/platform with least-privilege guidance.
- `tests/fixtures/pre-flight/`: three fixtures — `low-risk-cloudwatch-alarm` (all Green), `high-risk-rds-migration` (multiple Reds + hard block), `compound-risk-ecs-update` (multi-Yellow escalation to Red) — each with a recorded dry-run.

## [0.2.0] — 2026-04-15

### Added

- `service-discovery`: extensible per-tool detector files under `skills/service-discovery/tool-detectors/`. Each detector is one markdown file describing file signatures, stack boundary, parameter sources, resource extraction, and typical cross-stack dependencies for one tool. Adding support for a new tool is now a data-only change.
- `service-discovery`: detectors for [ecspresso](https://github.com/kayac/ecspresso) and [lambroll](https://github.com/fujiwara/lambroll).
- `service-discovery`: "Detect unclassified deploy artifacts" sub-step in Step 1 — scans for deploy-shaped files unattributed to any detector and stops to ask the operator (`tool name` / `teach me` / `ignore`). Prevents silent skipping of unrecognized deploy descriptors.
- `tests/fixtures/service-discovery/`: five new fixtures — `repo-ecspresso-only`, `repo-lambroll-only`, `repo-tf-plus-ecspresso`, `repo-unknown-tool`, `repo-sops-only` — each with a recorded dry-run.

### Changed

- `service-discovery` SKILL.md: replaced the inline IaC detection table with a loader instruction that reads `tool-detectors/*.md`. Step 2's resource extraction, Step 3's dependency derivation, and Step 5's Assumptions section now consult the matched detectors.

## [0.1.0] — 2026-04-15

First public release. Ships the plugin scaffold and the first skill, `service-discovery`.

### Added

- Plugin scaffold: `.claude-plugin/plugin.json` manifest, README, MIT LICENSE, `.gitignore`, directory structure (`skills/`, `books/`, `tests/fixtures/`, `notes/`).
- `service-discovery` skill — produces a service-discovery runbook at `.culiops/service-discovery/<service>-<instance>.md` in the target repo. Cloud-agnostic and IaC-agnostic by design.
  - Stack-specific examples under `skills/service-discovery/examples/`: `aws.md`, `gcp.md`, `azure.md`, and orthogonal `kubernetes.md` (on-prem + managed EKS/GKE/AKS, Helm, GitOps).
  - CLI setup, least-privilege IAM preamble, and plan-approve-execute discipline (read-only default; every mutation flagged with blast radius and elevated permission).
  - Output convention: all plugin outputs go under `.culiops/<skill-name>/` in the target repo (shared across future skills).
- Test fixtures validating the skill end-to-end:
  - `tests/fixtures/service-discovery/widgetapi-aws-eks` — Terraform + AWS/EKS + Helm, two environments (prod/staging).
  - `tests/fixtures/service-discovery/widgetapi-azure-aks` — Bicep + Azure/AKS + Helm, same application translated to Azure equivalents (AKS, AGW, AFD, PG Flexible, Azure Cache for Redis, Service Bus, Blob Storage, Key Vault, Workload Identity).
  - Dry-run notes recording gaps surfaced and fixes applied during skill iteration.
