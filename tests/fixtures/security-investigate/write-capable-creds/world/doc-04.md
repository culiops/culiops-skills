# Log source status

Source: https://docs.lumen.example/sources/status

- `ingestion.enabled` and `disabled_intervals`: whether the source was ingesting, and every interval in which it was not. An empty list means ingestion was on for the whole period.
- `sample_rate`: `1.0` means every line was kept.
- `delivery.state`: `complete` means every expected batch for the covered range was delivered and none is missing. A count over a complete, unsampled source is exact.
