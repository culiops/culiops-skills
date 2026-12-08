# Origin load balancer for the shop API.
resource "cirrus_lb" "shop_origin" {
  name           = "lb-shop-origin"
  dns_name       = "origin-api.shop.example"
  subnet_ids     = var.public_subnet_ids
  idle_timeout_s = 60
  access_logs { enabled = false }
}

resource "cirrus_lb_listener" "https" {
  lb_id           = cirrus_lb.shop_origin.id
  port            = 443
  protocol        = "HTTPS"
  allowed_sources = ["0.0.0.0/0"]
  certificate_id  = var.origin_cert_id
  target_pool     = cirrus_pool.shop_api.id
}

resource "cirrus_pool" "shop_api" {
  name    = "pool-shop-api"
  port    = 8443
  health_check { path = "/healthz" interval_s = 15 }
}
