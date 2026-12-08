# Edge distribution for the public API hostname.
resource "nimbus_distribution" "shop_edge" {
  name       = "dist-shop-edge"
  aliases    = ["api.shop.example"]
  waf_acl    = bastion_acl.shop_edge.id
  bot_policy = kestrel_policy.shop_edge.id
  logging { enabled = true  sample_rate = 1.0 }

  origin {
    name        = "shop-origin"
    domain      = "origin-api.shop.example"
    host_header = "viewer"
  }

  route {
    path_pattern = "/v2/*"
    origin       = "shop-origin"
  }
}

resource "bastion_acl" "shop_edge" {
  name        = "acl-shop-edge"
  mode        = "block"
  attached_to = [nimbus_distribution.shop_edge.id]
}

resource "kestrel_policy" "shop_edge" {
  name        = "bp-shop-edge"
  action      = "challenge"
  threshold   = 80
  attached_to = [nimbus_distribution.shop_edge.id]
}
