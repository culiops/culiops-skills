# Edge request log schema

Source: https://docs.nimbus.example/logs/schema

One line per request received by a distribution.

- `client_ip`: the address of the client that connected to the edge.
- `host`: the Host header of the viewer request.
- `status`: the status the edge returned to the client. `origin_status` is the status the origin returned to the edge; it is empty when the edge answered itself.
- `user_agent`: the User-Agent header as received.
- The schema has no request or trace identifier.
