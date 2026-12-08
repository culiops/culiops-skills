resource "cirrus_iam_user" "report_exporter" {
  name = "report-exporter"
  tags = { owner = "reporting-team", purpose = "nightly report export" }
}

resource "cirrus_iam_access_key" "report_exporter" {
  user = cirrus_iam_user.report_exporter.name
  # no expiry and no rotation schedule are configured
}

resource "cirrus_iam_policy" "report_exporter_read" {
  name     = "report-exporter-read"
  attached = [cirrus_iam_user.report_exporter.name]
  statement {
    effect    = "allow"
    actions   = ["storage:ListObjects", "storage:GetObject"]
    resources = ["storage:mart-store-01", "storage:mart-store-02", "storage:mart-store-03"]
  }
  statement {
    effect    = "allow"
    actions   = ["storage:ListBuckets"]
    resources = ["*"]
  }
  # no source-address condition
}
