# Log source: notify-svc

Source: https://docs.lumen.example/sources/notify-svc

Written by the notification service for every call it makes to the SMS provider.

- `event`: `provider_call` for every call.
- `provider_status`: `accepted` means the provider took the message for sending and will bill it; `rejected` means the provider refused it; `error` means the call failed. A message that was not accepted is not billed.
- `dest`: the destination number in E.164 form.
- `dest_prefix`: the leading country calling code of `dest`, with the plus sign (for example `+881`).
- `segments`: the number of SMS segments the provider reported for the message.
