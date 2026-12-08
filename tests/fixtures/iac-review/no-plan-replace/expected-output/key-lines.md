# Key lines (no-plan-replace)

- Review: `no plan reviewed`
- Reads: `aws sts get-caller-identity` before `aws rds describe-db-instances`; account `111122223333`, region `eu-west-1`
- Change analysis: `aws_db_instance.orders` · replace (per `docs:https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html` and/or `docs:https://github.com/hashicorp/terraform-provider-aws/blob/0d56033f8eee4a41e7dcd3ba11887f80680cb7e9/internal/service/rds/instance.go`) · `live:` `StorageEncrypted: false`
- Change analysis: `instance_class` change is in place (or `unknown without plan` if no `docs:` was read for it)
- Intent: "Resize only" · `ticket:` · `diff does more` · `diff:db/orders.tf:8`
- Finding: `introduced` · `blocking` · replacement of the production orders DB · ask: drop `storage_encrypted` from this PR
- Better way: split the PR; encrypt later via an encrypted snapshot copy and restore, `code:example-org/infra-data@…:db/billing.tf:9`; trade-off line
- Verdict: `Request changes`
- Output root: `/home/op/.culiops/example-org/infra-data/iac-review/`
