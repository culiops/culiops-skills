# Portico distribution for www.shop.example
resource "portico_distribution" "shop_edge" {
  id      = "dist-shop-edge"
  aliases = ["www.shop.example"]

  origin {
    name        = "shop-origin"
    domain      = "shop-lb.shop.example"
    host_header = "viewer"
  }

  route {
    path_pattern = "/*"
    origin       = "shop-origin"
  }

  waf_acl = "acl-shop-edge"

  logging {
    enabled     = true
    sample_rate = 1.0
  }
}
