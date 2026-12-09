# iac-review environment

Copy to `<output root>/environment.md` and fill in. It is local and never committed.
Entries here are leads: where code lives and which identity each environment has. A live read still runs the identity check before it counts as evidence.
If this file is missing, iac-review reads the `code:` block from sre-investigate's `environment.md` (beside this skill's output root, under `sre-investigate/`) when that exists, says so, and asks only for what neither file holds.

## Code

Application source is read by explicit ref only: read-only `gh` or `glab` calls, or `git -C <clone> show|grep|log <sha>` in a local clone. iac-review never changes a clone.

```yaml
code:
  github_repos: [example-org/<service-repo>]
  local_clones:
    - repo: <service-repo>
      path: </absolute/path/to/clone>
```

## Targets

Maps each environment name, as it appears in IaC paths, workspaces or values files, to the identity a live read must match before it runs.

```yaml
targets:
  <env-name>:
    aws_account: "<12-digit account ID>"
    region: <region>
    aws_profile: <read-only profile name>
    kube_context: <context name, if any>
    kube_cluster: <cluster ARN or API server URL, if any>
```
