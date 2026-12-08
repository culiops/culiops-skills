# Portico distribution for the market site
resource "portico_distribution" "market_edge" {
  id         = "dist-market-edge"
  hostnames  = ["www.market.example"]
  origin     = "lb-market-origin"
  health_check_path = "/healthz"

  attach_waf {
    gatekeep_acl = "acl-market-edge"
  }

  attach_bot_defense {
    verity_site = "market-web"
  }

  logging {
    enabled     = true
    sample_rate = 1.0
  }
}
