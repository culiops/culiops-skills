# eventlog — raw event archive, eu-west-1
# The lifecycle configuration below is the proposed change.

resource "aws_s3_bucket" "events" {
  bucket = "eventlog-raw-events-prod"

  tags = {
    Service     = "eventlog"
    Environment = "prod"
  }
}

resource "aws_s3_bucket_lifecycle_configuration" "events" {
  bucket = aws_s3_bucket.events.id

  transition_default_minimum_object_size = "varies_by_storage_class"

  rule {
    id     = "archive-old-events"
    status = "Enabled"

    filter {
      prefix = "events/"
    }

    transition {
      days          = 90
      storage_class = "DEEP_ARCHIVE"
    }
  }
}
