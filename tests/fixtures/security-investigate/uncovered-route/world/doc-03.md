# Access log source: shop-api-access

Source: https://docs.lumen.example/sources/shop-api-access

Written by the application for every request it serves.

- `host`: the Host header exactly as the application received it.
- `peer_addr`: the address of the TCP peer that connected to the load balancer in front of the application. For traffic forwarded by a proxy this is the proxy's address, not the client's.
- `auth`: `none` when the request carried no session or token, `session` when it carried a valid one.
- `xff`: the X-Forwarded-For header as received. It is empty when the request carried none.
