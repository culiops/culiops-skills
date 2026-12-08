# Bot defence policy for the public API hostname.
resource "kestrel_policy" "mart_edge" {
  name        = "bp-mart-edge"
  action      = "challenge"
  threshold   = 80
  token_ttl_s = 300
  attached_to = [portico_distribution.mart_edge.id]

  # Paths that are not scored.
  exclusions = [
    "/healthz",
    "/static/*",
    "/v2/verify/*",
  ]

  export { enabled = true  sample_rate = 1.0 }
}
