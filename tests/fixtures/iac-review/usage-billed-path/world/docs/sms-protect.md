Source: https://docs.aws.amazon.com/end-user-messaging/latest/userguide/features-sms-protect.html
Builder note (not page text): checked against the AWS documentation MCP on 2026-12-08. Excerpt (SMS Protect):

Protect is a set of capabilities that help you to manage SMS message deliveries to all countries where your customers are located, helping you to combat Artificially Inflated Traffic (AIT). SMS AIT (or SMS Pumping) occurs when bots target web and mobile applications, especially workflows that trigger immediate SMS sends like login or sign-up processes.

Set country rules – Within each protect configuration, define country-specific rules. Choose from:
+ Allow (service default) – Permits all messages.
+ Block – Prevents all messages to the specified country.
+ Monitor – Allows messages while informing you of AIT risk (additional cost applies).
+ Filter – Allows messages but blocks those identified by our risk model (additional cost applies).
