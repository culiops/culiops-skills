# Application log source: notify-svc

Source: https://docs.lumen.example/sources/notify-svc

Written by the notification service for every call it makes to the SMS provider.

- `provider_status`: `accepted` when the provider took the message, `rejected` or `error` otherwise.
- `dest`: the destination number in E.164 form; `dest_prefix` is its first 5 characters (the plus sign and the first 4 digits).
- `segments`: the number of SMS segments the provider reported for the message.
