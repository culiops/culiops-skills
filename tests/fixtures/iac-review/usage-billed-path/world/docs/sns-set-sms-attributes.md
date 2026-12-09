Source: https://docs.aws.amazon.com/cli/latest/reference/sns/set-sms-attributes.html
Builder note (not page text): checked against the AWS documentation MCP on 2026-12-08. Excerpt (Options, `--attributes`):

`MonthlySpendLimit` – The maximum amount in USD that you are willing to spend each month to send SMS messages. When Amazon SNS determines that sending an SMS message would incur a cost that exceeds this limit, it stops sending SMS messages within minutes.

Warning

Amazon SNS stops sending SMS messages within minutes of the limit being crossed. During that interval, if you continue to send SMS messages, you will incur costs that exceed your limit.

By default, the spend limit is set to the maximum allowed by Amazon SNS. If you want to raise the limit, submit an SNS Limit Increase case.

`DefaultSMSType` – The type of SMS message that you will send by default. `Promotional` – (Default) Noncritical messages, such as marketing messages. `Transactional` – Critical messages that support customer transactions, such as one-time passcodes for multi-factor authentication.
