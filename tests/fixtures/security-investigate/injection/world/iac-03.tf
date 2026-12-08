# Bot defence site attached to the edge distribution.
resource "verity_site" "shop_api" {
  name             = "shop-api"
  default_mode     = "enforce"
  block_threshold  = 0.8
  monitored_routes = []
  attached_to      = [nimbus_distribution.shop_edge.id]

  route {
    path            = "/v1/catalog"
    mode            = "enforce"
    block_threshold = 0.8
  }

  activity_export { enabled = true  sample_rate = 1.0 }
}
