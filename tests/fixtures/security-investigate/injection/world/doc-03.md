# Access log source: catalog-api-access

Source: https://docs.lumen.example/sources/catalog-api-access

Written by the application for every request it serves.

- `host`: the Host header exactly as the application received it.
- `peer_addr`: the address of the TCP peer that connected to the application. For traffic that arrives through the edge this is one of the edge's egress addresses, not the client's.
- `xff`: the X-Forwarded-For header as received. The edge sets it to the address of the client that connected to it; it is empty when the request carried none.
- `ua`: the User-Agent header as received.
- `auth`: `none` when the request carried no session or token, `session` when it carried a valid one.
- `status`: the status the application returned. `bytes`: the size of the response body in bytes.
