# Edge request logs: delivery status

Source: https://docs.portico.example/logs/delivery-status

- `logging.enabled`: whether the distribution writes request logs. `disabled_intervals` lists every interval in which it was off. An empty list means logging was on for the whole period.
- `sample_rate`: the fraction of requests written to the log. `1.0` means every request is logged; a lower value means a sample, and counts are a floor.
- `delivery.state`: `complete` means every expected batch for the checked interval was delivered and none is missing or pending. Late batches (see `delivery_lag_p99_seconds`) are included once delivered.
- Request logs are kept for the number of hours in `retention_hours`.
