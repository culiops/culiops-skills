# Edge distribution for the public catalog API.
resource "nimbus_distribution" "shop_edge" {
  name        = "dist-shop-edge"
  aliases     = ["api.shop.example"]
  waf_acl     = bastion_acl.shop_edge.id
  bot_defence = verity_site.shop_api.id
  logging { enabled = true  sample_rate = 1.0 }

  origin {
    name        = "catalog-origin"
    domain      = "catalog-origin.internal.shop.example"
    host_header = "viewer"
    timeout_s   = 30
  }

  route {
    path_pattern = "/v1/*"
    origin       = "catalog-origin"
  }
}
