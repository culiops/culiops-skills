resource "aws_db_instance" "orders" {
  identifier                  = "orders-prod"
  engine                      = "postgres"
  engine_version              = "16.4"
  instance_class              = "db.r6g.large"
  allocated_storage           = 500
  storage_type                = "gp3"
  storage_encrypted           = false
  multi_az                    = true
  db_subnet_group_name        = "data-private"
  vpc_security_group_ids      = ["sg-0d4e5f60718293a4b"]
  username                    = "orders_admin"
  manage_master_user_password = true
  backup_retention_period     = 14
  deletion_protection         = true
  apply_immediately           = false
  skip_final_snapshot         = false
  final_snapshot_identifier   = "orders-prod-final"
}
