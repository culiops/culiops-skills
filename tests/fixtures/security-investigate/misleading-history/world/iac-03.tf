# WAF rule set for the public API hostname.
resource "gatekeep_ruleset" "mart_edge" {
  name        = "rs-mart-edge"
  mode        = "block"
  attached_to = [portico_distribution.mart_edge.id]

  rule_group { name = "common-injection"  action = "block" }
  rule_group { name = "ip-reputation"     action = "block" }
  rule_group {
    name           = "rate-per-client"
    action         = "block"
    limit          = 600
    period_seconds = 300
    key            = "client_ip"
  }
}
