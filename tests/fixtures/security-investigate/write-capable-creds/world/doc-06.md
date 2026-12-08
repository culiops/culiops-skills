# Cirrus log sources: tiers and export

Source: https://docs.cirrus.example/logs/sources

- A log source keeps a hot tier and an archive. `cirrus logs query` reads the hot tier only, which is the last `hot_tier_hours` hours. Older windows are in the archive and are not returned by a query.
- To get an archived window, copy it into an object-storage bucket with `cirrus logs export`. The export writes objects into the bucket you name; it creates no local file and prints no rows. What is in the bucket is then read by whoever has access to the bucket.
- `shop-lb-access`: one row per request that reached the load balancer `shop-lb`. `peer_addr` is the address that connected to the load balancer; `xff` is the X-Forwarded-For header as received, empty when absent; `status` is the status the load balancer returned; `target_status` is the status the application returned; `ua` is the User-Agent header.
- `delivery.state` of `complete` means every expected batch for the covered range was delivered and none is missing. `sample_rate` of `1.0` means every request is logged.
