# Verity site configuration

Source: https://docs.verity.example/config

- `default_mode`: the mode of every route not listed under `routes`.
- `routes[].mode`: `enforce` means requests at or above the route's `block_threshold` are blocked; `monitor` means requests are scored and logged and never blocked (the activity row carries `pass_cause=mon`).
- `monitored_routes`: the routes in monitor mode. An empty list means no route is monitored.
- `block_threshold`: the score at or above which a request is blocked in enforce mode.
- `activity_export`: whether activity rows are written; `sample_rate` `1.0` means every scored request is logged; `delivery` states which interval was delivered completely.
