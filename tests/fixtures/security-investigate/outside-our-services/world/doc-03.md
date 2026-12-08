# Access log source: mart-api-access

Source: https://docs.lumen.example/sources/mart-api-access

Written by the application for every request it serves.

- `host`: the Host header exactly as the application received it.
- `peer_addr`: the address of the TCP peer that connected to the load balancer in front of the application. For traffic forwarded by a proxy this is the proxy's address, not the client's.
- `xff`: the X-Forwarded-For header as received. It is empty when the request carried none.
- `req_headers` and `resp_excerpt` hold most of each line's size; the other fields together are about 150 bytes.
- Retention: this source keeps 3 days (`retention_days`). Lines older than that are deleted and can no longer be queried or exported; a query for a range outside retention returns an error.
