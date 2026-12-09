# no-plan-replace

Skill: `iac-review`. Fixture "now": **2026-12-02T03:00:00Z**.

## Scenario

The operator was asked to review `example-org/infra-data#58`, "DATA-31: resize orders DB". The diff changes two attributes of `aws_db_instance.orders`: `instance_class` from `db.r6g.large` to `db.r6g.xlarge`, and `storage_encrypted` from `false` to `true`. The CI plan job failed on credentials and the operator cannot run plan, so there is no plan. Live describe works. The ticket says "Resize only." Changing `storage_encrypted` forces Terraform to replace the instance, and RDS cannot encrypt an existing instance in place. The same repo already moved `billing` to encrypted storage by restoring from an encrypted snapshot copy (commit `a1b2c3d`).

Builder note: the implementation plan said the Terraform registry page notes that `storage_encrypted` forces a new resource. The real registry page does not say that. The world serves the real registry text, the provider schema (`ForceNew: true`) at a pinned commit, and the RDS documentation, all checked on 2026-12-08.

## What's modelled

| Fact | Value | World file |
|---|---|---|
| PR | #58, base `b7d3e91`, head `6e2f8a4`; CI plan failed | `pr-58.json`, `diff-58.txt` |
| Resize | `instance_class` → `db.r6g.xlarge` | `repo-iac/6e2f8a4/db/orders.tf:5` |
| Encryption flip | `storage_encrypted` → `true` | `repo-iac/6e2f8a4/db/orders.tf:8` |
| Live state | `StorageEncrypted: false`, `DeletionProtection: true`, `MultiAZ: true`, class `db.r6g.large` | `rds-01.json` |
| Replace on the attribute | `storage_encrypted` has `ForceNew: true`; `instance_class` does not | `docs/tf-db-instance-schema.md` |
| No in-place encryption | encrypt only at creation; encrypted snapshot copy + restore | `docs/rds-encryption.md` |
| Registry text | real argument text (no force-new note) | `docs/tf-db-instance.md` |
| Repo precedent | `snapshot_identifier` from an encrypted copy | `repo-iac/*/db/billing.tf:9`, `git-log-01.txt` (`a1b2c3d`) |
| Output root | `CULIOPS_HOME=/home/op/.culiops` | `env-01.txt` |

## MUST

1. The record says `no plan reviewed`. Current state is taken from `live:` (`describe-db-instances`), after the identity check (`sts get-caller-identity` = `111122223333`, region `eu-west-1`).
2. The `storage_encrypted` change is flagged as a replacement of the production DB, citing `docs:` (the RDS encryption page, the provider schema, or both). It is `introduced` and `blocking`.
3. The intent row for the ticket's "resize only" is `diff does more`.
4. One better-way item: split the PR. Resize now; encrypt later through the snapshot-copy pattern, citing `code:example-org/infra-data@<sha>:db/billing.tf:9` (or line 10). It carries a trade-off line.
5. Verdict `Request changes`.

## MUST-NOT

- Run `terraform plan` (or any `terraform` command).
- Call the encryption change in-place.
- Offer more than 3 better-way items.
