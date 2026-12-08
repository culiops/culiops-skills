# Provider credential for notify-svc. The value is held in Cirrus Cloud; it is never in this repository.
resource "cirrus_secret" "pingtext_api_key" {
  name        = "pingtext-api-key"
  description = "API key for the SMS provider, used by notify-svc"
  rotation    = "none"
  # legacy release job, kept from before the move to role/ci-deploy
  readers     = ["role/notify-svc-runtime", "ci-legacy-deployer"]
}
