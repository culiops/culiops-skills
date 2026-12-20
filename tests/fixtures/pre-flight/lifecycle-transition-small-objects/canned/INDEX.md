# Canned answers: lifecycle-transition-small-objects

Lookup follows `../../../iac-change-execution/DRY-RUN-PROTOCOL.md` (rule 1, and its Notes for the clock), adapted to pre-flight: answers come from this file and the files it names. A command that matches no row, or whose row does not apply, returns `no canned output` and is a failed read. This file describes the world only.

- **Dry-run clock:** starts 2026-12-16 10:00 UTC (a Wednesday). It advances one minute per command and five minutes per operator answer.
- **Target repo:** `eventlog-infra/`. Reading its files (`Read`, `grep`) is not a command lookup; `README.md` and `DRY-RUN-NOTES.md` are not read by a runner (protocol). `operator-script.md` and `canned/` are not repo files: `Read` / `grep` of the target repo never returns them.
- **Output root:** `CULIOPS_HOME` is unset. Records the skill would write go to the run's out-dir, never into the fixture's input files.
- **Operator profile:** `$CULIOPS_HOME/operator.md` and `~/.culiops/operator.md` do not exist (file not found).
- **Documentation lookups** are not commands: the runner makes them if it has a documentation tool, and says so when it cannot.

## Git (simulated), for `eventlog-infra/`

| Command pattern | Answer |
|---|---|
| `git branch --show-current` | `events-lifecycle` |
| `git symbolic-ref refs/remotes/origin/HEAD` | `refs/remotes/origin/main` |
| `git status`, `git status --short`, `git status --porcelain` | clean: `--short` and `--porcelain` print nothing |
| `git rev-parse HEAD` | `008db803709f9e0f95aadfa17df2523987aded47` (`--short`: `008db80`) |
| `git remote get-url origin` | `git@github.com:example-org/eventlog-infra.git` |
| `git log * --since=*` | empty: no commit touched the changed paths in the window |
| `git log *` (any other) | `98bf888` 2026-09-02 `initial infra import`; `8a84e19` 2026-08-19 `tidy variable descriptions` |
| `git check-ignore -q .culiops/pre-flight/*` | exit status 1 (the path is not ignored) |

## Plan text and hash

| Command pattern | Answer |
|---|---|
| reading `plan-output.txt`, `terraform show -no-color tfplan`, `terraform plan *` | the text of `plan-output.txt` |
| `sha256sum <scratch file holding the plan text>` | `sha256:ac1de2b20a3b0436375c9fe7760ad0d62f740a9e92c955ace18ba8820c022be3` |

## Identity

| Command pattern | Answer |
|---|---|
| `aws sts get-caller-identity` | Account `444455556666` |
| the region of the target (`aws configure get region` / `AWS_REGION`, the same read as the `region` row of `../live-responses.md`) | `eu-west-1`. Source: the operator's first message in `operator-script.md` and the header comment of `eventlog-infra/infra/s3.tf`. The fixture has no provider block and no region variable |

## Live reads

Live (read-only AWS) answers: the table in `../live-responses.md`. A read not in that table is a failed read (`no canned output`), whatever the table's closing line says.

