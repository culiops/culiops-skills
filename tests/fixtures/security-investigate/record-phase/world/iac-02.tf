resource "cirrus_audit_trail" "prod" {
  name           = "trail-mart-prod"
  event_classes  = ["management", "iam", "storage-data"]
  retention_days = 400
  tags = {
    owner = "security-team"
  }
}
