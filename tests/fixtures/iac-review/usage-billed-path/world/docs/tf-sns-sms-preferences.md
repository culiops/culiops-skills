Source: https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/sns_sms_preferences
Builder note (not page text): checked against the provider repository (website/docs/r/sns_sms_preferences.html.markdown) on 2026-12-08. Excerpt:

# Resource: aws_sns_sms_preferences

Provides a way to set SNS SMS preferences.

## Argument Reference

* `monthly_spend_limit` - (Optional) The maximum amount in USD that you are willing to spend each month to send SMS messages.
* `default_sender_id` - (Optional) A string, such as your business brand, that is displayed as the sender on the receiving device.
* `default_sms_type` - (Optional) The type of SMS message that you will send by default. Possible values are: Promotional, Transactional
