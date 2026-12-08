# Application log source: notify-svc

Source: https://docs.lumen.example/sources/notify-svc

Written by notify-svc for every call it makes to the SMS provider.

- `event=provider_call`: one line per call made by this service.
- `provider_status=accepted`: the provider's API returned success for a call made by this service. It counts only this service's own calls; messages sent by any other client of the same provider account do not appear here.
- `segments`: the number of SMS segments the provider reported for the message.
