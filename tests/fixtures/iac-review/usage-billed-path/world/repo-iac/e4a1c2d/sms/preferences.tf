# Account-wide SMS settings for Amazon SNS.
resource "aws_sns_sms_preferences" "this" {
  default_sms_type  = "Transactional"
  default_sender_id = "EXAMPLEORG"
}
