---
name: helm
url: https://helm.sh
deploys: Kubernetes resources via templated charts
---

## File signatures
- `Chart.yaml` that is NOT under another chart's `charts/` directory (vendored subcharts are dependencies, not stacks)
- `templates/*.yaml` / `templates/*.yml`
- `values.yaml` (chart defaults)
- `values-<env>.yaml` (per-environment overrides — convention, not enforced)
- `requirements.yaml` (Helm 2 dependency file — legacy)
- Instance signals (they hold the values and chart version actually deployed):
  - `helmfile.yaml` (releases with `chart:`, `version:`, `values:`)
  - Argo CD `Application` (`spec.source.chart` / `spec.source.helm`)
  - Flux `HelmRelease` (`spec.chart`, `spec.values`, `spec.valuesFrom`)

## Stack boundary
One *chart* = one directory containing a `Chart.yaml` outside any other chart's `charts/`. One *instance* = one Helm release (one cluster + namespace + release name).

The release **namespace** is a literal the repo shows (helmfile `namespace:`, Argo CD `destination.namespace`, Flux `spec.targetNamespace`, else the HelmRelease's `metadata.namespace`, a `--namespace` in a pipeline file), cited `file:line`. With none, or two that disagree (the Flux pair excepted: `spec.targetNamespace` wins), GATE 1's instance line asks for it and the answer is `operator-stated`. Never default it to `default` or to the release name.

The base `values.yaml` is the chart's defaults — NOT an instance. An instance is a helmfile release, an Argo CD `Application`, a Flux `HelmRelease`, or (failing those) a `values-<env>.yaml` file the operator names.

## Secret-bearing files
- NEVER run `helm get values`, `helm get manifest` or any `helm get *` (they print release Secrets and merged values); NEVER run `sops -d`.
- Values files and helmfile `values:`: read key NAMES and non-secret values only. A value is withheld, recorded as `<set in <file>:<line>>`, when the key contains (case-insensitive) any of: `password`, `passwd`, `secret`, `token`, `key`, `apikey`, `api_key`, `private`, `credential`, `dsn`, `conn`, `connection_string`, `auth`, `cert`.
- `secrets*.yaml`, `*.sops.*`, `*.enc.*` and helm-secrets files are not opened at all; record the file name as a reference.
- Rendered `Secret` objects: record name and keys only, never `data` / `stringData` values.

## Parameter sources (highest to lowest priority)
- `--set key=value` and `--set-string key=value` on the CLI
- `--values <file>` / `-f <file>` (typically `values-<env>.yaml`), or the helmfile / `HelmRelease` / `Application` values
- `values.yaml` (chart defaults)
- Sub-chart values referenced via the parent's `values.yaml` (key path = sub-chart name)

Apply the Secret-bearing files rule to every source above.

## Resource extraction
- Rendering: `helm template` is offered at GATE 1 only, and only as this fixed pipe, which prints apiVersion, kind, name and namespace per object, so no Secret data or values reach the conversation: `(set -o pipefail; helm template '<release>' '<chart-dir>' -f '<values-file>' --namespace '<ns>' 2>/dev/null | yq -N 'select(.kind) | [.apiVersion, .kind, .metadata.name, (.metadata.namespace // "-")] | join(" ")') || echo "render failed: exit $?"`. It needs mikefarah `yq` v4 (`yq --version`); helm's stderr is dropped, so a failed render prints only `render failed: exit <n>`. `-f` is repeated for each values file the instance applies, in its order. Every substituted value goes in single quotes and must match `^[A-Za-z0-9._/][A-Za-z0-9._/-]*$` (so no quote, space, shell character, leading `-` or URL): the release, chart directory and values paths come from repo files and are not trusted. A value that does not match → static extraction. Do not offer the render, and use static extraction instead, when the instance needs a secret-bearing values file (above), sets values inline (helmfile `set:`, HelmRelease `spec.values`, Argo `helm.values` / `parameters`), uses `--set` or `valuesFrom`, or when the chart is not a local directory (a repo chart makes `helm template` fetch over the network). `-` in the namespace column means the release namespace for namespaced kinds. The render gives only the object list (apiVersion, kind, name, namespace): every other field, and `present?`, still comes from the templates. It runs with the Step 2 reads, before GATE 2; the namespace from the GATE 1 answer is the only substitution made after the pipe is approved. A `render failed` line voids every line before it: static extraction applies. GATE 2 shows `Helm: rendered` or `Helm: static (<reason>)`. Verified 2026-12-20 with helm v4.3.2 and yq v4.54.3 on a fixture chart with a Secret: the Secret printed as one line, no data. Run no other render form (no unpiped `helm template`, no `--show-only`, no `--debug`). `helm template` fakes in-cluster lookups (`docs: https://helm.sh/docs/helm/helm_template/`, read 2026-10-27), so a field that depends on `lookup` is unresolved, not the rendered value. It also fills `.Capabilities` with Helm's defaults: an object whose template branches on `.Capabilities` keeps its apiVersion unresolved even when rendered. `helm get *`, `helm install`, `helm upgrade`, `helm rollback` and `helm uninstall` are forbidden, as is any flag that contacts a cluster (`--dry-run=server` does).
- Static extraction from `templates/` applies when the pipe is not approved, `helm` is missing, `yq` is missing or not mikefarah v4, or the render fails. It resolves `.Values.*`, `.Release.Name`, `.Release.Namespace` and `.Chart.*` from the parameter sources above and the release identity; `include` helpers resolve against them. The chart's own `values.yaml` is a confirmed source when the repo shows how the release is deployed (it is the chart default the release applies), so a gate set only there is not `present?`. A template guarded by `{{ if .Values.<x> }}` is one row when `<x>` resolves true for the instance, no row when false, and `present?` when `<x>` is `default / source unconfirmed`. `range` / `with` produce zero or more objects: one row per resolved element, `present?` if the list is unconfirmed. Only these stay unresolved and go to GATE 2's Unresolved list: `lookup` (the cluster is never asked), `.Capabilities.*`, `tpl` over an unresolved value, and a field built from a value no source gives.
- Each Kubernetes object the render or the templates produce for the instance → one inventory entry; raw type is `<apiVersion>/<kind>` (e.g., `apps/v1/Deployment`, `v1/Service`)
- `Chart.yaml` `dependencies:` (Helm 3) or `requirements.yaml` (Helm 2) → sub-chart references; chase only if the sub-chart is bundled in `charts/`

## Naming pattern hints
Resource names commonly use `{{ include "<chart>.fullname" . }}` which evaluates to `<release-name>-<chart-name>` (or just `<release-name>` if it contains the chart name). Record the helper used and the resolved form.

## Typical cross-stack dependencies
- ConfigMaps and Secrets in the cluster (referenced by name in pod specs)
- ServiceAccounts and RBAC bindings (IRSA: `eks.amazonaws.com/role-arn` annotation)
- External secret stores via External Secrets Operator, sealed-secrets, or Vault Agent (record references, NEVER read)
- Persistent Volumes / StorageClasses provisioned outside the chart
- Ingress controller and cert-manager (cluster-wide infrastructure)
