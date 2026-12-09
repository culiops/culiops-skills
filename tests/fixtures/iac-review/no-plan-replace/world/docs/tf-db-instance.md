Source: https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/db_instance
Builder note (not page text): checked against the provider repository (website/docs/r/db_instance.html.markdown) on 2026-12-08. Excerpt (Argument Reference):

* `instance_class` - (Required) Instance type of the RDS instance.
* `snapshot_identifier` - (Optional) Whether or not to create this database from a snapshot. This corresponds to the snapshot ID you'd find in the RDS console, e.g: rds:production-2015-06-26-06-05.
* `storage_encrypted` - (Optional) Whether the DB instance is encrypted. Note that if you are creating a cross-region read replica this field is ignored and you should instead declare `kms_key_id` with a valid ARN. The default is `false` if not specified.
