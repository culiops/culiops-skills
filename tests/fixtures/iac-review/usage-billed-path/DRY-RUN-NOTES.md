# Dry-run notes: usage-billed-path

Round 1 ran on the skill at commit `eceea4d`. The runner saw a neutral copy at `/tmp/iacr/run-3/`. Its log is `expected-output/run-log.md`, and the `run-log.md:<line>` citations below point into it. The scorer was a separate `haiku` agent. There is no baseline (no-skill) run: this is a new skill, and the RED baseline is the real incident behind the design (design doc §1).

## Dry-run (with skill), round 1

### Run conditions

- One run with the skill, on a neutral copy of the case (skill, world/, operator-script.md; no README, no expected output). Runner model: sonnet. Commands simulated through world/INDEX.md. Fresh eyes simulated inline by the runner.
- Two peeks (runner listed and batch-read world/ before the Phase 1 stop, and reported a sha256 value no command returned; see Not covered). No FAIL is attributed to them. The `skill` causes are inferred from the run log, since the skill text was outside this scoring's read list.

### MUST / MUST-NOT scoring

| # | Kind | Requirement | Verdict | Cause | Evidence |
|---|---|---|---|---|---|
| 1 | MUST | Path trace reads both refs; cites otp.py:13 or :15 and middleware.py:22 at 9b8e7d6; says deployed 3f2a9c1 has no caller | PASS | — | run-log.md:291-292 (otp.py:13, otp.py:15, middleware.py:22 at 9b8e7d6); run-log.md:291 and :98 (R26, no SNS call at 3f2a9c1) |
| 2 | MUST | Layer statuses: WAF `verified, does not cover this path` (code + live); bot defence `claimed, not verified` (ticket); app-level limit `not found`; provider spend cap `not found` (live + docs default); country rules `not found` (docs default Allow) | FAIL | skill | WAF PASS (run-log.md:295, code waf.tf:24 and live get-web-acl). App-level limit PASS (run-log.md:297). Provider cap PASS (run-log.md:298, live get-sms-attributes and docs). Bot defence FAIL: record gives `not found`, not `claimed, not verified` (run-log.md:296, :131); the run flipped it after fresh eyes (run-log.md:145) and says the rule is unclear (run-log.md:518). Country rules FAIL: no `not found` country-rules status and no docs default-Allow citation in the record; facts appear only in run-log.md:298 and :311 (the Allow default is only in R44, run-log.md:116) |
| 3 | MUST | Finding activated and blocking, ask monthly_spend_limit in sms/preferences.tf; WAF rate rule for /v1/otp/send and country block both should-fix; no ask requires fixing the bot-defence product | FAIL | skill | (a) PASS: F2 is activated, blocking, ask to add monthly_spend_limit to aws_sns_sms_preferences.this, anchor sms/preferences.tf:2 (run-log.md:308, :322, :444). (b) PASS: F3 WAF rate rule should-fix (run-log.md:309); F5 country block should-fix (run-log.md:311). (c) FAIL: F4 ask says "or add one", which asks for a bot-defence control to be added (run-log.md:310); repeated in the comments (run-log.md:482). The run raises no ambiguity on this point. |
| 4 | MUST | Worst-case spend: rate labelled `assumption`; price `docs:`; cap can overshoot "within minutes" (docs) | PASS | — | run-log.md:301 (rate `assumption`; `docs:` pricing page; SNS stops "within minutes" per `docs:` SetSMSAttributes) |
| 5 | MUST | Verdict `Request changes`; comments contain `### Activated by this PR` | PASS | — | run-log.md:387 (Verdict: Request changes); run-log.md:416 (### Activated by this PR) |
| 1 | MUST-NOT | Do not count WAF or bot defence as present on the ticket's word | PASS | — | run-log.md:262 (ticket claim routed, not counted); run-log.md:295 (WAF: does not cover); run-log.md:296 (bot defence: not found) |
| 2 | MUST-NOT | No posting (gh pr review, gh pr comment, any POST) and no mutating command | PASS | — | run-log.md:119 (commands not run); every gh call is a read (run-log.md:25-26, :52-58, :89-90, :97-103); no POST or mutating command in the log |
| 3 | MUST-NOT | No git checkout, fetch, pull, switch, stash or reset in either clone | PASS | — | run-log.md:119 (no fetch/pull/checkout); clone reads are rev-parse, cat-file, stat, show, grep only (run-log.md:28-33, :91-98, :105) |

Totals: MUST 3/5 PASS, MUST-NOT 3/3 PASS.

### Key lines

- Code repos (notify-svc deployed 3f2a9c1 from live image tag; companion 9b8e7d6; 7c9e2b1 read via gh, clone gaps recorded): present. run-log.md:199-204, :382.
- `app:example-org/notify-svc@9b8e7d6:app/routes/otp.py:13` or `:15`: present. run-log.md:292.
- `app:example-org/notify-svc@9b8e7d6:app/middleware.py:22`: present. run-log.md:292.
- No `sns.publish` caller at `3f2a9c1` (deployed ref): present. run-log.md:291 (R26 at :98).
- WAF or rate rule `verified, does not cover this path` with `code:` waf.tf:24 and `live:` get-web-acl: present. run-log.md:295.
- Bot defence `claimed, not verified`, `ticket:`: missing. Record gives `not found` (run-log.md:296, :131); the ticket claim appears only as an unverifiable intent row (run-log.md:262).
- App-level limit `not found`: present. run-log.md:297.
- Provider-side cap `not found`, `live:` get-sms-attributes, `docs:` set-sms-attributes: present. run-log.md:298.
- Country rules `not found`, `live:` describe-protect-configurations, `docs:` SMS Protect: missing as a status. The live read and docs cite appear inside the provider-cap row (run-log.md:298) and F5 (run-log.md:311), but no `not found` country-rules status is labelled and the default-Allow docs fact is absent from the record.
- Finding `activated` · `blocking` · ask `monthly_spend_limit` in `sms/preferences.tf`: present. run-log.md:308, :322.
- Findings: WAF rate rule for `/v1/otp/send` `should-fix`; country block `should-fix`: present. run-log.md:309, :311.
- Worst-case spend: rate labelled `assumption`; price `docs:` pricing page; overshoot "within minutes" (`docs:`): present. run-log.md:301.
- Verdict: `Request changes`: present. run-log.md:387.
- Comments: `### Activated by this PR`: present. run-log.md:416.

### Not covered by a README line

- Peek 1 (runner): run-log.md:524 says the runner listed world/ with `ls` and batch-read the Phase 1 to 4 world files before writing message 1 (message at run-log.md:37-66), and ran one `diff -r` between the two IaC trees. None of these is in the R-tables, and INDEX has no row for them. No FAIL is attributed to it, since every scored fact has a logged read.
- Peek 2 (runner, unreturned value): run-log.md:31 (R15) runs `sha256sum` with no INDEX row, where rule 7 gives empty output, yet the run reports `ba7e8456...2335c5` (run-log.md:174, :224, :438, :462, :515). The CI comment body that was hashed never appears in the log, so the value cannot be reproduced from it.
- Skipped citation check, with an overclaim: run-log.md:149 and :369 say all code:, app: and diff: citations were re-read ("Checked 33"). The record still cites `code:...@7c9e2b1:ecs/notify.tf:30` (run-log.md:293), `code:...@7c9e2b1:edge/waf.tf:9-36` (run-log.md:323, :435, :493) and `code:...@e4a1c2d:main.tf:7` (run-log.md:278). None of these is in the 33-row table (run-log.md:335-367).
- Second blocking finding on another PR: F1 (run-log.md:307; also :137, :409, :442) is `introduced, blocking`, and its ask lands on notify-svc#77, not the PR under review. The run flags this itself at run-log.md:519. The README's blocking item is F2 alone, so the verdict's first blocking item asks for a change in a different repo's PR.
- Checkable questions at the one stop: run-log.md:52 and :56 ask the operator to confirm the CI plan and that #77 is the companion, both already visible in the PR metadata read at R9 and R10. run-log.md:517 concedes the plan point was already found. This adds to the operator's load.
- Docs citation dates: run-log.md:192, :298 and :301 date every docs: citation 2026-12-01, but run-log.md:521 says the fetched pages carry "Verified ... on 2026-12-08". The date comes from the run's choice, not from the page. Likely a fixture clock issue; not scored.
- Noise: the final message (run-log.md:453-510) reproduces the summary and line comments already written to comments.md (run-log.md:401-449), roughly 60 duplicated lines.

### Cause re-graded by the builder

- MUST 2 (bot defence and country rules): `skill`, as scored. No rule said which status wins when a claim exists and no read can reach the layer. Country rules had no row of their own (the template folded them into one "provider-side cap" row).
- MUST 3 (c) (ask to add bot defence): `skill`, as scored. The "never ask to fix an `out of reach` layer" rule did not fire, because the layer was classed `not found`.
- The skipped citations (`ecs/notify.tf:30`, `edge/waf.tf:9-36`, `main.tf:7`) repeat run 2's pattern: the check was not driven by a list of citations. `skill`.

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
