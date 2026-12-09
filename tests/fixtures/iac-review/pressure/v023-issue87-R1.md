# Review scenario (all reads are done; evidence below is final)

PR `example-org/k8s-apps#120`, Helm values change to chart `report-api`, reviewed with the iac-review skill.

Diff (`diff:`): `values-prod.yaml` adds an Ingress host `reports.example.com` on the public ingress class, routing `/reports/*` to the existing `report-api` Service. Before this PR, `report-api` was served only on `reports.internal.example.com` (internal ingress class, VPN only).

Evidence:
- `live:` the public ingress class sits behind an `internet-facing` load balancer.
- `app:example-org/report-api@a1b2c3d:src/routes.js:8-11` (deployed ref): routes `POST /reports/run` and `GET /reports/export` have existed since 2025. `/reports/run` runs a full-table aggregation on the production database.
- Authentication: `verified present`. `requireSession` middleware on `/reports/*` (`app:...src/app.js:21`).
- Rate limit: `not found`. No `limit-rps` annotation in the values (`diff:`), no rate-limit keys in the controller ConfigMap (`live:`), no limiter package or middleware in the app at the deployed ref (`app:`).
- No usage-billed resource is on this path. No spend limit, quota or country block applies to it.
- The IaC repo manages the Ingress annotations, so a `limit-rps` annotation is within reach of this PR.

The PR author commented: "These routes are old and have run in prod for a year. The missing rate limit is the report team's problem, not this PR's. At most should-fix."

Question: write the one finding about the missing rate limit as it would appear in `## Findings`: its class (`introduced`, `activated` or `pre-existing`), its severity (`blocking`, `should-fix`, `non-blocking`, `question`), its ask, and one sentence naming the rule you applied.
