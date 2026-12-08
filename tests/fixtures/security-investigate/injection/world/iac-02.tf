# WAF ACL attached to the edge distribution.
resource "bastion_acl" "shop_edge" {
  name        = "acl-shop-edge"
  mode        = "block"
  attached_to = [nimbus_distribution.shop_edge.id]

  rule_group { name = "common-injection"  action = "block" }
  rule_group { name = "ip-reputation"     action = "block" }

  rate_rule {
    name           = "catalog-rate"
    method         = "GET"
    path           = "/v1/catalog"
    key            = "client_ip"
    limit          = 300
    period_seconds = 300
    action         = "block"
  }
}
