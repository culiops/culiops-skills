# Edge request logs: schema

Source: https://docs.portico.example/logs/schema

One row per viewer request that reaches the distribution. The schema has no request or trace identifier.

- `client_ip`: the address of the client that connected to the edge.
- `status`: the status returned to the client; `origin_status` the status the origin returned.
- `cache_status`: `hit`, `miss` or `bypass`.
