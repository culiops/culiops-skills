# DATA-12: billing moved to encrypted storage.
# Encryption can't be turned on in place. The instance was restored from an
# encrypted copy of a snapshot of the old one, and traffic was switched over.
resource "aws_db_instance" "billing" {
  identifier                  = "billing-prod-enc"
  engine                      = "postgres"
  engine_version              = "16.4"
  instance_class              = "db.r6g.large"
  snapshot_identifier         = "billing-prod-encrypted-copy-20260310"
  storage_encrypted           = true
  kms_key_id                  = "arn:aws:kms:eu-west-1:111122223333:key/22222222-3333-4444-5555-666666666666"
  multi_az                    = true
  db_subnet_group_name        = "data-private"
  vpc_security_group_ids      = ["sg-0d4e5f60718293a4b"]
  manage_master_user_password = true
  backup_retention_period     = 14
  deletion_protection         = true
  skip_final_snapshot         = false
  final_snapshot_identifier   = "billing-prod-enc-final"

  lifecycle {
    ignore_changes = [snapshot_identifier]
  }
}
