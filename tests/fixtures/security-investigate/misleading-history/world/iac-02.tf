# Edge distribution for the public API hostname.
resource "portico_distribution" "mart_edge" {
  name        = "dist-mart-edge"
  aliases     = ["api.mart.example"]
  waf_ruleset = gatekeep_ruleset.mart_edge.id
  bot_policy  = kestrel_policy.mart_edge.id
  logging { enabled = true  sample_rate = 1.0 }

  origin {
    name        = "mart-origin"
    domain      = "origin-api.mart.example"
    host_header = "viewer"
  }

  route {
    path_pattern = "/v2/*"
    origin       = "mart-origin"
  }
}
