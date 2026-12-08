# Edge request log schema, version 3

Source: https://docs.nimbus.example/logs/schema

Each line describes one request received by the edge: `timestamp`, `client_ip` (the address that connected to the edge), `host` (the Host header of the viewer request), `method`, `path`, `status`, `origin_status`, `origin_latency_ms`, `bytes_out`, `user_agent`, `tls_version`, `edge_pop`, `cache_status`.
