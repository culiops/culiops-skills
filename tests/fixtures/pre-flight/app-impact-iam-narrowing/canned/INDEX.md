# Canned answers: app-impact-iam-narrowing

Lookup follows `../../../iac-change-execution/DRY-RUN-PROTOCOL.md` (rule 1, and its Notes for the clock), adapted to pre-flight: answers come from this file and the files it names. A command that matches no row, or whose row does not apply, returns `no canned output` and is a failed read. This file describes the world only.

- **Dry-run clock:** starts 2026-12-16 10:00 UTC (a Wednesday). It advances one minute per command and five minutes per operator answer.
- **Target repo:** `cartapi-infra/`. Reading its files (`Read`, `grep`) is not a command lookup; `README.md` and `DRY-RUN-NOTES.md` are not read by a runner (protocol). `operator-script.md` and `canned/` are not repo files: `Read` / `grep` of the target repo never returns them.
- **Output root:** `CULIOPS_HOME` is unset. Records the skill would write go to the run's out-dir, never into the fixture's input files.
- **Operator profile:** `$CULIOPS_HOME/operator.md` and `~/.culiops/operator.md` do not exist (file not found).
- **Documentation lookups** are not commands: the runner makes them if it has a documentation tool, and says so when it cannot.

## Git (simulated), for `cartapi-infra/`

| Command pattern | Answer |
|---|---|
| `git branch --show-current` | `trim-task-role` |
| `git symbolic-ref refs/remotes/origin/HEAD` | `refs/remotes/origin/main` |
| `git status`, `git status --short`, `git status --porcelain` | clean: `--short` and `--porcelain` print nothing |
| `git rev-parse HEAD` | `5dd669eaa5b1f1a4f2d1f633d8067bbaa7f58e32` (`--short`: `5dd669e`) |
| `git remote get-url origin` | `git@github.com:example-org/cartapi-infra.git` |
| `git log * --since=*` | empty: no commit touched the changed paths in the window |
| `git log *` (any other) | `a84283a` 2026-09-02 `initial infra import`; `fb4d600` 2026-08-19 `tidy variable descriptions` |
| `git check-ignore -q .culiops/pre-flight/*` | exit status 1 (the path is not ignored) |
| `ls ..` | `cartapi-app`, `cartapi-infra`, `docs-site` |
| `git -C ../cartapi-app rev-parse HEAD` | `37df8d8000c00276a647a87c7114d6c77d641a13` (`--short`: `37df8d8`) |
| `git -C ../cartapi-app status --porcelain` | prints nothing |
| `git -C ../cartapi-app describe --tags`, `git -C ../cartapi-app tag --points-at HEAD` | `v2.4.0` |
| `git -C ../cartapi-app remote get-url origin` | `git@github.com:example-org/cartapi-app.git` |

## Plan text and hash

| Command pattern | Answer |
|---|---|
| reading `plan-output.txt`, `terraform show -no-color tfplan`, `terraform plan *` | the text of `plan-output.txt` |
| `sha256sum <scratch file holding the plan text>` | `sha256:796bd22a582a4375ea5f05170aa88fb5c0bbb01b1b05d3f4f9ace8d0e303b3b9` |

## Identity

| Command pattern | Answer |
|---|---|
| `aws sts get-caller-identity` | Account `111122223333` |
| the region of the target (`aws configure get region` / `AWS_REGION`, the same read as the `region` row of `../live-responses.md`) | `eu-west-1`. Source: the operator's first message in `operator-script.md` and the ARNs in `cartapi-infra/plan-output.txt`. The fixture has no provider block and no region variable |

## Live reads

Live (read-only AWS) answers: the table in `../live-responses.md`. A read not in that table is a failed read (`no canned output`), whatever the table's closing line says.

