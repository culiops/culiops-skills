# culiops-skills: working rules

## Changing or adding a skill: verification budget

Two build sessions measured 634M and 664M tokens (2026-12, v0.20 and v0.21). Multi-turn dry-run runners were 40–60% of that, about 10M tokens per run. The main thread, at 480–530 turns, was another 22–25%. A test earns its cost only where it can catch something. Pick the check by the kind of edit:

| Edit | Check | Not this |
|---|---|---|
| Fact, label, template slot, description, example text | `grep`, `python3 -m pytest tests/` (structure and size) and reading the diff | any agent run |
| A discipline rule (the agent rationalizes skipping a step) | Single-turn micro-test: a subagent gets the skill text plus one pressure scenario and answers once, with no tools. Run 2–3 reps per arm and score by reading. A failure already seen in a real session counts as the RED baseline. | a multi-turn dry run |
| A new skill, or a new stop, phase or workflow shape | One full fixture dry run at the end, once per fixture | dry runs after each fix round |

- Subagents run `sonnet` by default. `haiku` is for mechanical scoring. `opus` is only for design judgement.
- Split sessions by phase: spec → `/clear` → implement → `/clear` → verify. The plan file is the handoff.
- **Primary measurement is real use.** A periodic review of real sessions (for example `2026-12-08-skill-improvement-prompt.md`) beats synthetic runs. Each CHANGELOG entry says which check each change got.

## Size budget

Every `SKILL.md` is loaded in full on every real use and every test, so each added line is paid for forever.

- `tests/test_skill_budget.py` caps each `SKILL.md` in bytes.
- An addition that would pass the cap is paid for by trimming the same skill first: duplicated rules, or long reference text moved to a file loaded on demand.
- Raising a cap is a decision for the founder, recorded in the CHANGELOG with the reason.
- Prefer the smallest form that fixes the failure: a Red Flag row, a template slot or a self-check clause before new prose.

## Content rules

- No organisation-specific facts (accounts, service names, channels, time zones, team rules) in skills. Those belong in each user's `environment.md`, CLAUDE.md or operator profile.
- Iron Laws and hard blocks are changed only by an explicit founder decision.
