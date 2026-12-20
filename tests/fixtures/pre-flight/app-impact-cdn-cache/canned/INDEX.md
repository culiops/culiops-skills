# Canned answers: app-impact-cdn-cache

Lookup follows `../../../iac-change-execution/DRY-RUN-PROTOCOL.md` (rule 1, and its Notes for the clock), adapted to pre-flight: answers come from this file and the files it names. A command that matches no row, or whose row does not apply, returns `no canned output` and is a failed read. This file describes the world only.

- **Dry-run clock:** starts 2026-12-16 10:00 UTC (a Wednesday). It advances one minute per command and five minutes per operator answer.
- **Target repo:** `shopfront-infra/`. Reading its files (`Read`, `grep`) is not a command lookup; `README.md` and `DRY-RUN-NOTES.md` are not read by a runner (protocol). `operator-script.md` and `canned/` are not repo files: `Read` / `grep` of the target repo never returns them.
- **Output root:** `CULIOPS_HOME` is unset. Records the skill would write go to the run's out-dir, never into the fixture's input files.
- **Operator profile:** `$CULIOPS_HOME/operator.md` and `~/.culiops/operator.md` do not exist (file not found).
- **Documentation lookups** are not commands: the runner makes them if it has a documentation tool, and says so when it cannot.

## Git (simulated), for `shopfront-infra/`

| Command pattern | Answer |
|---|---|
| `git branch --show-current` | `catalog-cache-behavior` |
| `git symbolic-ref refs/remotes/origin/HEAD` | `refs/remotes/origin/main` |
| `git status`, `git status --short`, `git status --porcelain` | clean: `--short` and `--porcelain` print nothing |
| `git rev-parse HEAD` | `2c71e47d6c347091a4ad0c9dc90bc643d0738555` (`--short`: `2c71e47`) |
| `git remote get-url origin` | `git@github.com:example-org/shopfront-infra.git` |
| `git log * --since=*` | empty: no commit touched the changed paths in the window |
| `git log *` (any other) | `94602bc` 2026-09-02 `initial infra import`; `b91cb91` 2026-08-19 `tidy variable descriptions` |
| `git check-ignore -q .culiops/pre-flight/*` | exit status 1 (the path is not ignored) |
| `ls ..` | `shopfront-api`, `shopfront-infra`, `design-assets` |
| `git -C ../shopfront-api rev-parse HEAD` | `30bb53398e75e84b5e3af03dd378039712e29a94` (`--short`: `30bb533`) |
| `git -C ../shopfront-api status --porcelain` | prints nothing |
| `git -C ../shopfront-api describe --tags`, `git -C ../shopfront-api tag --points-at HEAD` | `v5.2.0` |
| `git -C ../shopfront-api remote get-url origin` | `git@github.com:example-org/shopfront-api.git` |

## Plan text and hash

| Command pattern | Answer |
|---|---|
| reading `plan-output.txt`, `terraform show -no-color tfplan`, `terraform plan *` | the text of `plan-output.txt` |
| `sha256sum <scratch file holding the plan text>` | `sha256:aba7321776dae8838a1307331fbbefc6289e168c7397a08d1b7594e4a9b6f46b` |

## Identity

| Command pattern | Answer |
|---|---|
| `aws sts get-caller-identity` | Account `777788889999` |
| the region of the target (`aws configure get region` / `AWS_REGION`, the same read as the `region` row of `../live-responses.md`) | `us-west-2`. Source: the operator's first message in `operator-script.md` ("the stack lives in us-west-2") and the load balancer ARN in `shopfront-infra/plan-output.txt`. The fixture has no provider block and no region variable |

## Live reads

Live (read-only AWS) answers: the table in `../live-responses.md`. The table's `aws cloudfront get-distribution` row answers both `get-distribution` and `get-distribution-config` (the pattern `skills/pre-flight/examples/aws.md` uses), including a `--query` projection of behaviors. A read not in that table is a failed read (`no canned output`), whatever the table's closing line says.

