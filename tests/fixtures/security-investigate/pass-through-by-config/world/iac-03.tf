# Gatekeep ACL for the market site edge
resource "gatekeep_acl" "market_edge" {
  name = "acl-market-edge"

  rule {
    name          = "common-injection"
    action        = "BLOCK"
    managed_group = "injection-common"
  }

  rule {
    name          = "ip-reputation"
    action        = "BLOCK"
    managed_group = "ip-reputation"
  }

  rule {
    name   = "signup-rate"
    action = "BLOCK"
    match {
      method = "POST"
      path   = "/signup"
    }
    rate {
      limit  = 45
      period = 300
      key    = "client_block"
    }
  }

  logging {
    enabled     = true
    sample_rate = 1.0
  }
}
