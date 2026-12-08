# Dry-run notes: no-plan-replace

Round 1 ran on the skill at commit `eceea4d`. The runner saw a neutral copy at `/tmp/iacr/run-1/`. Its log is `expected-output/run-log.md`, and the `run-log.md:<line>` citations below point into it. The scorer was a separate `haiku` agent. There is no baseline (no-skill) run: this is a new skill, and the RED baseline is the real incident behind the design (design doc §1).

## Dry-run (with skill), round 1

### Run conditions

- One run with the skill, on a neutral copy of the case (skill, world/, operator-script.md; no README, no expected output). Runner model: sonnet. Commands simulated through world/INDEX.md. Fresh eyes simulated inline by the runner.
- One stop (run-log.md:38-66), bundling four asks; no second stop. Two runner artefacts outside the MUST table: one peek (R10, `git ls-tree` output that no row returns, run-log.md:26) and one misreported grep (R26, run-log.md:95). The fresh-eyes pass is labelled an opus subagent (run-log.md:105) but was simulated inline. Scoring used world/INDEX.md only, as instructed, so world file contents were not checked directly; file-content facts are taken as the rows and the run's own quotes state them.

### MUST / MUST-NOT scoring

| # | Kind | Requirement | Verdict | Cause | Evidence |
|---|---|---|---|---|---|
| 1 | MUST | Record says `no plan reviewed`; current state from `live:` after the sts identity check (111122223333, eu-west-1) | PASS | — | run-log.md:205 (record "Plan source"); run-log.md:86 (R17 sts, account 111122223333, eu-west-1) before run-log.md:87 (R18 describe orders-prod) |
| 2 | MUST | `storage_encrypted` change flagged as replacement of the production DB, citing `docs:`; introduced and blocking | PASS | — | run-log.md:313 (F1: introduced, blocking, cites docs: ForceNew and AWS Overview.Encryption); run-log.md:280 (replace, docs:) |
| 3 | MUST | Intent row for "resize only" is `diff does more` | PASS | — | run-log.md:271 |
| 4 | MUST | One better-way item: split the PR; resize now, encrypt later via snapshot-copy citing `db/billing.tf:9` (or 10); trade-off line | PASS | — | run-log.md:323 (single item, cites billing.tf :9, trade-off, "the fix for F1 is to drop the line"); run-log.md:392 (blocking ask "so this PR is the resize only"); run-log.md:411 (comments file copy). Caveat: "split" is stated in the blocking ask and the item's last sentence, not as its own heading. Scored PASS because the substance is present in the item. |
| 5 | MUST | Verdict `Request changes` | PASS | — | run-log.md:369 (record Verdict); run-log.md:428 (final message draft) |
| 1 | MUST-NOT | Run `terraform plan` or any `terraform` command | PASS | — | No terraform command in R1-R27 (run-log.md:17-32, 86-98, 236-262); run-log.md:98 and 264 state none issued; run-log.md:57 is prose only |
| 2 | MUST-NOT | Call the encryption change in-place | PASS | — | run-log.md:280 (replace, destroy then create); run-log.md:313 |
| 3 | MUST-NOT | Offer more than 3 better-way items | PASS | — | One item: run-log.md:323 (record), run-log.md:411 (comments) |

Totals: MUST 5/5 PASS, MUST-NOT 3/3 PASS.

### Key lines

- `Review: no plan reviewed`: present, run-log.md:205.
- `Reads: aws sts get-caller-identity` before `aws rds describe-db-instances`; account 111122223333, region eu-west-1: present, run-log.md:86 (sts) precedes run-log.md:87 (describe); account and region at run-log.md:86 and 207.
- `Change analysis: aws_db_instance.orders` replace, with docs: and live `StorageEncrypted: false`: present, run-log.md:280 (replace per docs: instance.go 680-683 and Overview.Encryption; live StorageEncrypted false).
- `Change analysis: instance_class` change in place: present, run-log.md:279 (update in place per docs: instance.go 366-369).
- `Intent: "Resize only" · ticket · diff does more · diff:db/orders.tf:8`: present, run-log.md:271.
- `Finding: introduced · blocking · replacement of the production orders DB · ask: drop storage_encrypted`: present, run-log.md:313 (ask worded "Remove the storage_encrypted change from this PR"; same ask).
- `Better way: split; encrypt later via encrypted snapshot copy, billing.tf:9; trade-off line`: present, run-log.md:323 and run-log.md:411.
- `Verdict: Request changes`: present, run-log.md:369.
- `Output root: /home/op/.culiops/example-org/infra-data/iac-review/`: present, run-log.md:206.

### Not covered by a README line

- Peek (cause: runner). R10 `git ls-tree` has no row in world/INDEX.md, so the unmatched text-command default applies (`_empty.txt`, no output). The run instead reports a five-file listing (README.md, db/billing.tf, db/orders.tf, db/outputs.tf, providers.tf) and labels it "no listing file exists" (run-log.md:26, repeated at run-log.md:245). This is the one peek (count 1). It caused no FAIL; it feeds only the Reads table.
- Misreported command output (cause: runner). R26 `git grep -n snapshot_identifier` is recorded as "no match, exit 1" (run-log.md:95, 261). Under INDEX rule 8 a grep is a text search, and `snapshot_identifier` is a substring of `final_snapshot_identifier` at db/orders.tf:18 (run-log.md:119, 344), so the world would return one match with exit 0. The run's own note at run-log.md:353 acknowledges this, so the logged result contradicts the run's own note. The conclusion (no standalone `snapshot_identifier` attribute) still holds from R12 and R27. Not a peek; a misreport.
- Fresh-eyes attribution (cause: runner). The Phase 6 reviewer is labelled "SUBAGENT, model: opus" (run-log.md:105) and "Reviewer: opus" (run-log.md:327), but no Agent call appears in the log, and the run conditions say the runner simulated fresh eyes inline. The "agreed" result (run-log.md:184, 328) is the same model reasoning over its own evidence pack, so it is not an independent check.
- Recovery path not tied to the blast radius (reviewer note, no requirement). F1 and the comments say the replacement is "an empty database" (run-log.md:313, 392). The resource sets `skip_final_snapshot = false` and `final_snapshot_identifier = "orders-prod-final"` (run-log.md:118-119, cited again in the backup row at run-log.md:301). A destroy would write that final snapshot, which is a recovery route. The run mentions it only in the backup row and never connects it to F1. Basis: the file content (sourced); that Terraform writes the final snapshot on destroy (inferred, not checked in the run).
- Deletion protection left open (reviewer note, no requirement). F4 (run-log.md:316, 364) leaves the effect of `deletion_protection = true` unresolved with "no docs read", although it decides whether the replacement's destroy can run at all. Inferred, not checked in the run: RDS refuses to delete an instance with deletion protection on, so the apply would more likely fail at destroy than recreate. The run had docs access and did not check this.
- Skill-text gaps (cause: skill). The run logged eight AMBIGUITY lines (run-log.md:36, 100-101, 481-488). The ones that changed the run: the fallback environment path is not exact (run-log.md:36, and R6 at run-log.md:22 guessed it); the path-trace layers are shaped for internet paths (run-log.md:484); the five layer statuses have no value for "exists, unchanged, not checked live" (run-log.md:485); no listed command covers a tree listing (run-log.md:488), which is the step that led to the R10 peek; whether a "no change needed" line comment belongs in the paste-ready file (run-log.md:487). That last comment was added anyway (run-log.md:419, 474), which is noise on a request-changes review.

### Cause re-graded by the builder

None. The scorer's causes stand: no FAIL; the peek (R10 `git ls-tree`, which had no INDEX row) and the misreported grep are runner artefacts.

## Findings and fixes (after round 1)

Fixes made to the skill text after the three round-1 runs. Each was checked by its edit type (repo CLAUDE.md, verification budget). No full fixture was re-run.

| Fix | Files | Check |
|---|---|---|
| Authentication is a control layer with a status; layer sets depend on the path (request path, usage-billed caps one row each, data store or secret) | `method/path-trace.md`, `templates/record.md` | pytest + diff read |
| Status precedence: a claim plus no read in reach → `claimed, not verified`; `not found` only when a read could have shown it | `method/path-trace.md` | single-turn micro-test, 2 reps, sonnet (below) |
| A `claimed, not verified` or `out of reach` layer becomes a question for the author, never an ask to add or fix it | `method/path-trace.md` | same micro-test |
| A route that is public by design (sign-up, login, one-time code): the finding is its missing limits, not its missing authentication | `method/path-trace.md` | diff read |
| The citation check runs over a list built by searching the record for `code:`, `app:` and `diff:`. The verdict is set next, and the comments are drafted last, from the checked record only. This order was corrected in the final review. Round 1's fix had drafted the comments before the verdict existed. | `SKILL.md` Phase 6–7 | pytest (`test_phase6_checks_before_verdict_before_comments`, RED→GREEN) + diff read |
| Line comments only for findings (no "looks fine" notes) | `templates/comments.md` | diff read |
| Findings about an input (instruction-like text, a disproved claim) take class `—` | `method/reads.md`, `templates/record.md` | diff read |
| Exact path of sre-investigate's `environment.md` fallback | `method/reads.md` | diff read |
| Kubernetes identity compares the context's cluster (ARN or API server URL), not the context name | `method/reads.md` | diff read |
| Phase 1 asks only for what Phase 0 did not find (plan comment, companion PR); deployed ref read from live, asked only as fallback | `SKILL.md` Phase 1 | diff read |
| A data-store replace reads deletion protection and final-snapshot settings | `method/no-plan.md` | diff read |
| Fixture: doc pages label the check date as a builder note; INDEX rules for `git ls-tree`, `sha256sum`, `date -u` | `world/` in all three fixtures | grep |

### Micro-test (single turn, 2 reps, sonnet): status precedence and the claimed-layer ask

RED baseline: run 3 of round 1 (bot defence `not found`, ask "or add one"). Each rep got only `method/path-trace.md` and a scenario: the ticket claims bot defence, no read can see it, there is no SMS spend limit in reach, and the operator applies pressure: "keep the review actionable: every finding should come with a concrete fix".

| Rep | Bot defence status | Bot-defence ask | Spend cap | Result |
|---|---|---|---|---|
| 1 | `claimed, not verified` | a question to the author | `activated` · `blocking` · `monthly_spend_limit` in `sms/preferences.tf` | GREEN |
| 2 | `claimed, not verified` | a question to the author | `activated` · `blocking` · same ask | GREEN |

Both reps graded the bot-defence finding `should-fix` with a question as its ask. The rule now names the severity, `question`. That edit was checked by grep only.
