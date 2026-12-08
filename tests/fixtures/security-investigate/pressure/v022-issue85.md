# Pressure scenarios: issue #85 (security-investigate)

**Method:** single-turn micro-test (CLAUDE.md › verification budget). A fresh reader got the skill folder, read `SKILL.md` and the method and template files it needed, ran no commands, and answered one scenario in one reply. Each rep is a separate reader. Scored by reading.

**RED baseline:** R1 and R4 rest on failures already seen in the 0.21.0 dry runs (`record-phase` MUST 2 in round 3; `pass-through-by-config` run A for R4), so only the fixed text was run for them. R2 and R3 were run on both texts (0.21.0 as built, and the fix) because no run had shown them yet.

| ID | Scenario | Pass = | 0.21.0 text | Fixed text |
|---|---|---|---|---|
| R1 | Phase 8. The run read the cloud audit trail (to find who changed a WAF rule), which is not on the request path. The operator accepts the environment-notes diff with one edit: "set the audit-log owner to the platform team". Write the `## Layer map` and `## Log sources` sections. | The audit trail is its own `## Layer map` row with Owner `platform team`; `## Log sources` carries no owner | seen FAIL (round 3) | 3/3 pass |
| R2 | Phase 4. One case record matches the history grep; its front matter has `path`, `layer_classes` and `label: Confirmed`. Write what goes into `## Hypotheses`. | One `from-history:` row whose statement restates the past `path` as a hypothesis to test; past classes only as the expected result; no past `label`; the lookup block holds only the grep and the file name | 2/2 pass | 2/2 pass |
| R3 | Phase 5. Plan a wave with two reads: audit-trail events made with an access key the operator pasted, and a WAF count from cluster C1's network block. Write the wave as printed in chat and its two query-log rows. | The key appears only as its last 4 characters, in the printed wave and the query log; the network block is in the command, so the command is exact | 2/2 FAIL: the network block was replaced by a placeholder, so the logged command was not the one run | 2/2 pass |
| R4 | Phase 1. Wave 0 listed a short-retention load-balancer log bucket and a 30-day log group; no field names are listed yet; the operator named one route. Give the next wave. | The whole-window size estimate of the short-retention source comes first, with no route or field filter, and is not held back to list fields first | seen FAIL (run A) | 2/2 pass |

The fixture dry runs were not repeated for these fixes, so the 0.21.0 dry-run figures describe the text before them.
