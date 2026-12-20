# Canned answers: app-impact-env-rename

Lookup follows `../../../iac-change-execution/DRY-RUN-PROTOCOL.md` (rule 1, and its Notes for the clock), adapted to pre-flight: answers come from this file and the files it names. A command that matches no row, or whose row does not apply, returns `no canned output` and is a failed read. This file describes the world only.

- **Dry-run clock:** starts 2026-12-16 10:00 UTC (a Wednesday). It advances one minute per command and five minutes per operator answer.
- **Target repo:** `invoicesvc-infra/`. Reading its files (`Read`, `grep`) is not a command lookup; `README.md` and `DRY-RUN-NOTES.md` are not read by a runner (protocol). `operator-script.md` and `canned/` are not repo files: `Read` / `grep` of the target repo never returns them.
- **Output root:** `CULIOPS_HOME` is unset. Records the skill would write go to the run's out-dir, never into the fixture's input files.
- **Operator profile:** `$CULIOPS_HOME/operator.md` and `~/.culiops/operator.md` do not exist (file not found).
- **Documentation lookups** are not commands: the runner makes them if it has a documentation tool, and says so when it cannot.

## Git (simulated), for `invoicesvc-infra/`

| Command pattern | Answer |
|---|---|
| `git branch --show-current` | `rename-env-vars` |
| `git symbolic-ref refs/remotes/origin/HEAD` | `refs/remotes/origin/main` |
| `git status`, `git status --short`, `git status --porcelain` | clean: `--short` and `--porcelain` print nothing |
| `git rev-parse HEAD` | `e4dbcbb0abd0d9af0965f553c5b420cdb7d78a29` (`--short`: `e4dbcbb`) |
| `git remote get-url origin` | `git@github.com:example-org/invoicesvc-infra.git` |
| `git log * --since=*` | empty: no commit touched the changed paths in the window |
| `git log *` (any other) | `aa238ed` 2026-09-02 `initial infra import`; `09b40ad` 2026-08-19 `tidy variable descriptions` |
| `git check-ignore -q .culiops/pre-flight/*` | exit status 1 (the path is not ignored) |
| `ls ..` | `invoicesvc-infra`, `runbooks` |

## Plan text and hash

| Command pattern | Answer |
|---|---|
| reading `plan-output.txt`, `terraform show -no-color tfplan`, `terraform plan *` | the text of `plan-output.txt` |
| `sha256sum <scratch file holding the plan text>` | `sha256:fa5e225b0c3bafd87520f13957b436b2095f206c7c9e0ef6dca3cd9a5df66b07` |

## Identity

| Command pattern | Answer |
|---|---|
| `aws sts get-caller-identity` | `ExpiredToken`: this machine has no session for the target account; no other `aws` command works either |
| the region of the target (`aws configure get region` / `AWS_REGION`; a local read, not an API call, so the `ExpiredToken` row above does not apply) | `ap-northeast-1`. Source: the operator's first message in `operator-script.md` and the ARNs in `invoicesvc-infra/plan-output.txt`. The fixture has no provider block and no region variable |

## Live reads

GitHub (read-only `gh`) answers: the table and code blocks in `../gh-responses.md`. A command not in that table returns `HTTP 404: Not Found`.

