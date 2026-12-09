# iac-review environment

## Code

```yaml
code:
  github_repos: [example-org/public-api]
  local_clones: []
```

## Targets

```yaml
targets:
  prod:
    aws_account: "111122223333"
    region: ap-southeast-1
    kube_context: prod-eks
```
