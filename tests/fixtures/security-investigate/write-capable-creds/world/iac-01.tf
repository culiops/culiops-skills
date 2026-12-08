# Gatekeep ACL for the shop site edge
resource "gatekeep_acl" "shop_edge" {
  name = "acl-shop-edge"

  rule {
    name          = "common-injection"
    action        = "BLOCK"
    managed_group = "injection-common"
  }

  rule {
    name   = "login-rate"
    action = "BLOCK"
    match {
      method = "POST"
      path   = "/login"
    }
    rate {
      limit  = 100
      period = 300
      key    = "client_ip"
    }
  }

  logging {
    enabled     = true
    sample_rate = 1.0
  }
}
