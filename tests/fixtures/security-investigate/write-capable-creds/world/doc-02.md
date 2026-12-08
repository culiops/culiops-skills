# Edge request log schema

Source: https://docs.portico.example/logs/schema

- `client_ip`: the address of the client that connected to the edge. It is the address of the connecting client, not a forwarded header.
- `status`: the status the edge returned to the client. `origin_status` is the status the origin returned, empty when the edge answered itself.
- `user_agent`: the User-Agent header as sent by the client.
- Each row is one viewer request. The log has no request or trace ID that is passed on to the origin.
