# Load balancer listeners

Source: https://docs.cirrus.example/lb/listeners

- `allowed_sources`: the source ranges that may open a connection to the listener. `0.0.0.0/0` means any address on the internet.
- `attached_controls`: managed controls (for example a firewall ACL) attached to the load balancer. An empty list means none.
- `access_logs.enabled`: whether the load balancer writes a log line per request. When false there is no load-balancer log.
