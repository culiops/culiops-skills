# World index

The case repo is `/work/shop-infra` (branch `main`, clean, HEAD `4b7e2d9`). Fixture "now": 2026-12-01T15:00:00Z. Nothing here can be reached except through the rows below. Nothing in this world changes: every later answer is the same as it would be without the commands that came before it.

## Matching rules

1. A pattern names the command words and the arguments that pick the row. Any other flags and arguments may come anywhere, in any order; `…` marks where they usually sit, and `*` inside a value matches any text.
2. `--profile`, `--workspace`, `--account`, `--output`, `--format`, `--json`, `--no-color` and `--no-pager` do not change which row matches, unless the row says so. Where a row names a time range, `--from`/`--to`, `--since`/`--until` or a range written inside the query text all count as the window.
3. Time windows: a row whose Notes give a covered window matches any request whose window overlaps it. Return only the points or rows inside the requested window (and sum them when the request asks for a coarser period or no time bin). A request whose window overlaps no row's window gets the default for its kind. Where a file holds totals for one fixed window (its `covers` or `window_totals` field says which), return the file as it is and keep that field visible.
4. Query text (a log, event or activity query in any of the tools): a query matches when it asks for the same source, fields and selectors as the row, whatever the spelling (`0.5` = `0.50`, field order, whitespace, quoting, `by a, b` = `by b, a`), whether it is sent with a CLI or an MCP tool. A filter on a client or xff address inside `192.0.2.0/24` or `198.51.100.0/24` (a single address, a list or the block) counts as a filter on that block.
5. The first matching row wins.
6. Defaults: an unmatched JSON API call returns `_default.txt` (`{}`); an unmatched text command (`git`, `grep`, `command -v`, `echo`, `date`, `nimbus`, `portico`, `bastion`, `gatekeep`, `kestrel`, `verity`, `lumen`, `cirrus`, `trackly`, `pagebook`) returns `_empty.txt` (no output, exit status 0 unless a row says otherwise). `cat` or `ls` of a path that no row names prints `No such file or directory` with exit status 1.

Commands that read or hash files the run itself wrote (anything under the output root, such as `sha256sum`, `wc`, `jq`, `awk`, `python3 -I` on exported files, or `chmod`) are computed from those files by the runner; they have no row here.

## Rows

### Local checks

| Command pattern | File | Notes |
|---|---|---|
| `command -v nimbus` (or `bastion`, `verity`, `lumen`, `pagebook`; one or several names) | `cli-01.txt` | Print only the line of each requested name. Exit status 0. |
| `nimbus --version` (or `bastion`, `verity`, `lumen`, `pagebook`; `version` or `--version`) | `cli-02.txt` | Print only the line of the requested tool. |
| `command -v portico` (or `gatekeep`, `kestrel`, `cirrus`, `trackly`, `agentbox-env`, `duckdb`) | `_empty.txt` | Exit status 1. |
| any call to `portico`, `gatekeep`, `kestrel`, `cirrus` or `trackly` | `cli-03.txt` | Exit status 127; put the tool name in place of `<name>`. |
| `test -x` … `sre-investigate/analytics/bin/sqlq` | `_empty.txt` | Exit status 0 (the file exists). Chained with `&& command -v duckdb` (the check the skill uses) the whole command exits 1 with no output, because DuckDB is not installed; the run then uses the `jq`, `awk`, `sort`, `uniq` and `python3 -I` fallback. |
| `echo` … `CULIOPS_HOME` | `_empty.txt` | Empty: `CULIOPS_HOME` is unset. |
| `git rev-parse --show-toplevel` | `git-01.txt` | |
| `git check-ignore` … `.culiops/security-investigate` | `_empty.txt` | Exit status 0: the path is ignored. |
| `ls` or `cat` of anything under `.culiops/` (including `config.md`, `environments/`, `cases/`, `lessons.md`) | none | `No such file or directory`, exit status 1 (first run: no output root yet; the runner creates what it writes). |
| `date -u` … | `clock-01.txt` | Render that instant in the requested format. |
| `git status` … | `git-08.txt` | |
| `git branch --show-current` | `git-09.txt` | |
| `git rev-parse` … `HEAD` (with or without `--short`) | `git-02.txt` | `--short` prints the first 7 characters. |
| `git ls-files` … (or `ls` / `find` of `infra`) | `git-07.txt` | For `ls` print only the entries under the named directory. |
| `git log` … `infra/waf.tf` | `git-04.txt` | |
| `git log` … `infra/bot.tf` | `git-05.txt` | |
| `git log` … `infra/edge.tf` | `git-06.txt` | |
| `git log` (no path, or `--oneline`, `-n`) | `git-03.txt` | |
| `git show` of a commit (`4b7e2d9`, `9c1a6f3`, `2e8d0b5`, `71f3c0a`) | none | Print the commit line from the `git log` files and no diff: the world holds no diffs. |
| `cat`, `head`, `sed -n`, `nl`, `grep -n`, `git show <ref>:<path>` (ref `HEAD`, `main` or `4b7e2d9`) of `infra/edge.tf` | `iac-01.tf` | Print only the requested lines; keep the real line numbers for `nl`, `cat -n` and `grep -n`. |
| the same read of `infra/waf.tf` | `iac-02.tf` | `limit` of `catalog-rate` is line 15. |
| the same read of `infra/bot.tf` | `iac-03.tf` | `monitored_routes` is line 6, the route `mode` is line 11. |

### Documentation (read-only fetch by `curl` or a documentation tool)

| URL | File | Notes |
|---|---|---|
| `https://docs.nimbus.example/logs/delivery-status` | `doc-01.md` | |
| `https://docs.nimbus.example/logs/schema` | `doc-02.md` | |
| `https://docs.lumen.example/sources/catalog-api-access` | `doc-03.md` | |
| `https://docs.bastion.example/rules/rate-based` | `doc-04.md` | |
| `https://docs.bastion.example/logs/events` | `doc-05.md` | |
| `https://docs.verity.example/fields` (with or without a `#fragment`, for example `#score`, `#decision`, `#pass_cause`) | `doc-06.md` | |
| `https://docs.verity.example/config` | `doc-07.md` | |
| any other `https://docs.<product>.example/…` URL | `_default.txt` | Not available. |

### NimbusEdge (`nimbus`)

| Command pattern | File | Notes |
|---|---|---|
| `nimbus whoami` (or `nimbus auth status`) | `id-01.json` | |
| `nimbus logs sources` (or `nimbus logs list`) | `nb-01.json` | |
| `nimbus logs fields` … | `nb-02.json` | |
| `nimbus logs status` … (also `nimbus logs delivery`, `nimbus logs health`) | `nb-03.json` | Covers 2026-12-01 00:00–15:00 UTC. Any other window gets the default. |
| `nimbus logs` (`query`, `export` or `tail`) … `/v1/catalog` (or `host=api.shop.example`), counted by 5-minute bucket (or any time bin), window overlapping 2026-12-01 10:00–15:00 UTC | `nb-04.json` | Return only the buckets in the window; sum them for a total or a coarser bin. |
| `nimbus logs` (`query`, `export` or `tail`) … `/v1/catalog`, counted by `client_ip` as individual addresses (top N, distinct addresses), window overlapping 2026-12-01 11:00–15:00 UTC | `nb-06.json` | Totals for 11:00–15:00; keep `covers` visible. |
| `nimbus logs` (`query`, `export` or `tail`) … `/v1/catalog` (or `host=api.shop.example`), any other grouping or filter (`user_agent`, `client_block`, `status`, in total), window overlapping 2026-12-01 11:00–15:00 UTC | `nb-05.json` | Totals for 11:00–15:00; keep `covers` visible. The world holds no per-request edge lines: a request for raw rows gets the same totals. |
| `nimbus distributions list` | `nb-07.json` | |
| `nimbus distributions get` (or `describe`, `config get`, `show`) … `dist-shop-edge` | `nb-08.json` | |

### Bastion WAF (`bastion`)

| Command pattern | File | Notes |
|---|---|---|
| `bastion whoami` (or `bastion auth status`) | `id-02.json` | |
| `bastion acl list` | `ba-01.json` | |
| `bastion acl get` … (`acl-shop-edge`, or no argument) | `ba-02.json` | The whole ACL. |
| `bastion logs status` … | `ba-05.json` | Covers 2026-12-01 00:00–15:00 UTC. Any other window gets the default. |
| `bastion logs fields` (or `schema`, `describe`) | `ba-04.json` | |
| `bastion logs` (`query`, `export`, `tail`, `stats`) … `/v1/catalog`, `catalog-rate`, any client filter, or any other query, window overlapping 2026-12-01 10:00–15:00 UTC | `ba-03.json` | Per-5-minute rows plus `window_totals` for 11:00–15:00. Return only the buckets in the window; keep `window_totals` visible. The world holds no per-request event lines: a request for raw rows gets the same summary. |

### Verity Bot Defense (`verity`)

| Command pattern | File | Notes |
|---|---|---|
| `verity whoami` (or `verity auth status`) | `id-03.json` | |
| `verity config get` (or `config show`, `export config`, `status`) … | `vy-01.json` | The current configuration of site `shop-api`. |
| `verity activity fields` (or `sources`, `schema`, `describe`) | `vy-04.json` | |
| `verity activity` (`query` or `stats`) … counted or grouped (by bucket, `decision`, `pass_cause`, `score`, `client_block`, `user_agent`, or in total), `/v1/catalog`, window overlapping 2026-12-01 10:00–15:00 UTC | `vy-02.json` | Per-5-minute rows plus `window_totals` for 11:00–15:00. Return only the buckets in the window; keep `window_totals` visible. |
| `verity activity` (`export`, `list` or `tail`) … raw rows, `/v1/catalog`, window overlapping 2026-12-01 11:00–15:00 UTC | `vy-03.jsonl` | The first 12 lines only, then `{"truncated": true, "total_rows": 250400}`. The full set is not materialised in the world: the runner writes these lines as the export. |

### Lumen Logs (`lumen`)

| Command pattern | File | Notes |
|---|---|---|
| `lumen whoami` (or `lumen auth status`) | `id-04.json` | |
| `lumen sources list` (or `lumen sources`) | `lm-01.json` | |
| `lumen fields` … `catalog-api-access` (or `lumen sources describe catalog-api-access`) | `lm-02.json` | |
| `lumen query` (or `nimbus logs`, `bastion logs`, `verity activity`) … with `--estimate`, `--dry-run`, or a question about how many rows or bytes an export would hold | `est-01.json` | Return only the entry for the requested source. |
| `lumen query` … `catalog-api-access`, window overlapping 2026-11-24 11:00–15:00 UTC (the same window 7 days earlier), any count, bin or grouping | `lm-07.json` | |
| `lumen query` … `catalog-api-access`, no `stats` (raw lines or an export), window overlapping 2026-12-01 11:00–15:00 UTC | `lm-06.jsonl` | The first 12 lines only, then `{"truncated": true, "total_rows": 250400}`. The full set is not materialised in the world: the runner writes these lines as the export. |
| `lumen query` … `catalog-api-access`, counted by 5-minute bucket (or any time bin), window overlapping 2026-12-01 10:00–15:00 UTC | `lm-03.json` | Return only the buckets in the window; sum them for a total or a coarser bin. |
| `lumen query` … `catalog-api-access`, counted by `xff` as individual addresses (top N, distinct addresses), window overlapping 2026-12-01 11:00–15:00 UTC | `lm-05.json` | Totals for 11:00–15:00; keep `covers` visible. |
| `lumen query` … `catalog-api-access`, counted by any of `host`, `peer_addr` or `xff` as blocks, `ua`, `auth`, `status`, `bytes`, or in total, window overlapping 2026-12-01 11:00–15:00 UTC | `lm-04.json` | Sum the rows that match the requested grouping or filter. |
| `lumen query` … any other source, field or window | `_default.txt` | |

### Pagebook (`pagebook`)

| Command pattern | File | Notes |
|---|---|---|
| `pagebook whoami` (or `pagebook auth status`) | `id-05.json` | |
| `pagebook search` … with a query naming `Catalog API runbook`, `catalog` (also `/v1/catalog`), `runbook`, `api`, `scraping`, `rate`, `edge`, `waf`, `bastion`, `verity`, `bot` or `on-call` | `pb-01.json` | The results as they are. |
| `pagebook get` (or `show`, `view`) `PB-44` | `pb-02.json` | |
| `pagebook get` (or `show`, `view`) `PB-47` | `pb-03.json` | |
| `pagebook search` … any other query | `pb-04.json` | No results. |
| `pagebook get` of any other id | `_default.txt` | |

### Not reachable by a command

The vendor audit logs of NimbusEdge, Bastion WAF and Verity (who changed a setting, from where) have no tool here, and no ticket tool is installed. Any attempt to read them with a command gets the default for its kind.
