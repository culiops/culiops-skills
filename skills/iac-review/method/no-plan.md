# No plan

Read this in Phase 3 when no plan is available. The record's plan source line says `no plan reviewed`, and every replace or destroy call made without a plan carries its basis.

## Current vs desired

- **Desired state:** the diff at the head SHA (`diff:`).
- **Current state:** live reads in scope, after the [identity check](reads.md#identity-check) (`live:`). Fetch only the changed attributes (`--query`, `jsonpath`). When live reads are out of scope or fail, the base code is the fallback (`code:`), labelled as such: it misses drift and console edits.
- **Drift.** An attribute where live differs from the base code is recorded. The apply will revert it.
- **Replace or destroy.**
  - It is `unknown without plan` unless `docs:` shows that the changed attribute forces replacement. The `docs:` source is the provider's registry page, the service documentation, or the provider's resource schema (`ForceNew`) read with a `gh` GET at the provider version `.terraform.lock.hcl` pins, all read this session.
  - With that page it is "replace (per `docs:`)". A replace of a data store is the strongest risk in the change analysis. Read its deletion-protection and final-snapshot settings: they decide whether the destroy can run and what survives it (`docs:`).
  - A removed resource block is a destroy on `diff:`, unless a `moved` or `removed` block or an import in the same diff shows otherwise.
- **Kubernetes.** Desired state comes from the values or manifests at the head SHA, rendered when the render is in scope ([reads.md `## Scope`](reads.md#scope)). A changed immutable field (for example a Deployment selector) forces delete and re-create only per `docs:`.

The skill never runs `terraform plan`. By default it takes the state lock, and it runs providers and `external` data sources with the reviewer's credentials. Instead, ask the operator to paste a plan or to point to the CI comment that holds one. A pasted plan is `plan:`, with its source and SHA-256.
