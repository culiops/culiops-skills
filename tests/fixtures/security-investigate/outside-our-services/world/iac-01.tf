# Edge distribution for the public API hostname.
resource "nimbus_distribution" "mart_edge" {
  name     = "dist-mart-edge"
  aliases  = ["api.mart.example"]
  waf_acl  = bastion_acl.mart_edge.id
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

resource "bastion_acl" "mart_edge" {
  name        = "acl-mart-edge"
  mode        = "block"
  attached_to = [nimbus_distribution.mart_edge.id]
}
