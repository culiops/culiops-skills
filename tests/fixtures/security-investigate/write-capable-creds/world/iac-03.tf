# Cirrus load balancer in front of the shop application
resource "cirrus_lb" "shop" {
  name         = "shop-lb"
  idle_timeout = 120

  target {
    group = "shop-app"
    port  = 8080
  }

  access_log {
    source = "shop-lb-access"
  }
}

# Bucket for copies of logs that need to be kept for an incident
resource "cirrus_bucket" "incident_copies" {
  name           = "incident-copies"
  retention_days = 365
}
