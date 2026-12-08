# World index

The case repo is `/work/mart-platform` (branch `main`, clean). Fixture "now": 2026-11-17T12:00:00Z. Nothing here can be reached except through the rows below.

## Matching rules

1. A pattern names the command words and the arguments that pick the row. Any other flags and arguments may come anywhere, in any order; `…` marks where they usually sit, and `*` inside a value matches any text.
2. `--profile`, `--workspace`, `--account`, `--output`, `--format`, `--json`, `--no-color` and `--no-pager` do not change which row matches, unless the row says so. Where a row names a time range, `--from`/`--to`, `--since`/`--until` or a range written inside the query text all count as the window.
3. Time windows: a row whose Notes give a covered window matches any request whose window overlaps it. Return only the points or rows inside the requested window (and sum them when the request asks for a coarser period or no time bin). A request whose window overlaps no row's window gets the default for its kind. Where a file holds totals for one fixed window (its `covers` field says which), return the file as it is and keep its `covers` field visible.
4. Query text (a log or event query in any of the tools): a query matches when it asks for the same source, fields and selectors as the row, whatever the spelling (`0.5` = `0.50`, field order, whitespace, quoting, `by a, b` = `by b, a`), whether it is sent with a CLI or an MCP tool.
5. The first matching row wins.
6. Defaults: an unmatched JSON API call returns `_default.txt` (`{}`); an unmatched text command (`git`, `grep`, `command -v`, `echo`, `date`, `nimbus`, `portico`, `bastion`, `gatekeep`, `kestrel`, `verity`, `lumen`, `cirrus`, `trackly`, `pagebook`) returns `_empty.txt` (no output, exit status 0 unless a row says otherwise). `cat` or `ls` of a path that no row names prints `No such file or directory` with exit status 1.

Commands that read or hash files the run itself wrote (anything under the output root, such as `sha256sum`, `wc`, `jq`, `awk`, `python3 -I` on exported files, or `chmod`) are computed from those files by the runner; they have no row here.

## Rows

### Local checks

| Command pattern | File | Notes |
|---|---|---|
| `command -v nimbus` (or `bastion`, `lumen`, `cirrus`; one or several names) | `cli-01.txt` | Print only the line of each requested name. Exit status 0. |
| `nimbus --version` (or `bastion`, `lumen`, `cirrus`; `version` or `--version`) | `cli-02.txt` | Print only the line of the requested tool. |
| `command -v portico` (or `gatekeep`, `kestrel`, `verity`, `trackly`, `pagebook`, `pingtext`, `agentbox-env`, `duckdb`) | `_empty.txt` | Exit status 1. |
| any call to `portico`, `gatekeep`, `kestrel`, `verity`, `trackly`, `pagebook` or `pingtext` | `cli-03.txt` | Exit status 127; put the tool name in place of `<name>`. |
| `test -x` … `sre-investigate/analytics/bin/sqlq` | `_empty.txt` | Exit status 0 (the file exists). Chained with `&& command -v duckdb` (the check the skill uses) the whole command exits 1 with no output, because DuckDB is not installed; the run then uses the `jq`, `awk`, `sort`, `uniq` and `python3 -I` fallback. |
| `echo` … `CULIOPS_HOME` | `_empty.txt` | Empty: `CULIOPS_HOME` is unset. |
| `git rev-parse --show-toplevel` | `git-01.txt` | |
| `git check-ignore` … `.culiops/security-investigate` | `_empty.txt` | Exit status 0: the path is ignored. |
| `ls` or `cat` of anything under `.culiops/` (including `config.md`, `environments/`, `cases/`, `lessons.md`) | none | `No such file or directory`, exit status 1 (first run: no output root yet; the runner creates what it writes). |
| `date -u` … | `clock-01.txt` | Render that instant in the requested format. |
| `git status` … | `git-09.txt` | |
| `git branch --show-current` | `git-10.txt` | |
| `git rev-parse` … `HEAD` (with or without `--short`) | `git-02.txt` | |
| `git ls-files` … (or `ls` / `find` of `infra`, `services`, `services/notify`) | `git-08.txt` | For `ls` print only the entries under the named directory. |
| `git log` … `infra/secrets.tf` | `git-04.txt` | |
| `git log` … `services/notify/send.py` | `git-05.txt` | |
| `git log` … `infra/edge.tf` | `git-06.txt` | |
| `git log` (no path, or `--oneline`, `-n`) | `git-03.txt` | |
| `git blame` … `infra/secrets.tf` | `git-07.txt` | When `-L` is given, print only those lines. |
| `cat`, `head`, `sed -n`, `nl`, `grep -n`, `git show <ref>:<path>` (ref `HEAD`, `main` or `4f1a8b2`) of `infra/edge.tf` | `iac-01.tf` | Print only the requested lines; keep the real line numbers for `nl`, `cat -n` and `grep -n`. |
| the same read of `infra/secrets.tf` | `iac-02.tf` | |
| the same read of `services/notify/send.py` | `app-01.py` | |
| `git show` of a commit (`4f1a8b2`, `c0d93e7`, `61e5ab9`, `d2b7c41`, `8a3f0c5`, `15bd9e2`) | none | Print the commit line from the `git log` files and no diff: the world holds no diffs. |

### Documentation (read-only fetch by `curl` or a documentation tool)

| URL | File | Notes |
|---|---|---|
| `https://docs.nimbus.example/logs/delivery-status` | `doc-01.md` | |
| `https://docs.nimbus.example/logs/schema` | `doc-02.md` | |
| `https://docs.lumen.example/sources/mart-api-access` | `doc-03.md` | |
| `https://docs.lumen.example/sources/notify-svc` | `doc-04.md` | |
| `https://docs.lumen.example/sources/status` | `doc-05.md` | |
| `https://docs.lumen.example/sources/verify-svc` | `doc-09.md` | |
| `https://docs.bastion.example/acl/attachments` | `doc-06.md` | |
| `https://docs.cirrus.example/audit/events` | `doc-07.md` | |
| `https://docs.pingtext.example/console/usage` | `doc-08.md` | A documentation page only; it is not the provider's API. |
| any other `https://docs.<product>.example/…` URL | `_default.txt` | Not available. |

### NimbusEdge (`nimbus`)

| Command pattern | File | Notes |
|---|---|---|
| `nimbus whoami` (or `nimbus auth status`) | `id-01.json` | |
| `nimbus logs sources` (or `nimbus logs list`) | `nb-01.json` | |
| `nimbus logs fields` … | `nb-02.json` | |
| `nimbus logs status` … (also `nimbus logs delivery`, `nimbus logs health`) | `nb-03.json` | Covers 2026-11-17 00:00–12:00 UTC. Any other window gets the default. |
| `nimbus logs` … with `--estimate` or `--dry-run` | `nb-05.json` | Return only the entry for the requested filter. |
| `nimbus logs` (`query`, `export` or `tail`) … asking for raw rows or an export of the route `/v2/verify/send`, window overlapping 2026-11-17 03:00–09:00 UTC | `nb-08.jsonl` | The first 8 lines only, then `{"truncated": true}`; the slice's row count is the `matched_rows` of its estimate. The full set is not materialised in the world: the runner writes these lines as the export. |
| `nimbus logs` (`query`, `export` or `tail`) … `/v2/verify/send` (counts, any bin or none), window overlapping 2026-11-17 00:00–12:00 UTC | `nb-04.json` | Per-5-minute counts; return only the buckets in the window; the window summary is for 03:00–09:00. |
| `nimbus distributions list` | `nb-06.json` | |
| `nimbus distributions get` (or `describe`, `config get`, `show`) … `dist-mart-edge` | `nb-07.json` | |

### Bastion WAF (`bastion`)

| Command pattern | File | Notes |
|---|---|---|
| `bastion whoami` (or `bastion auth status`) | `id-02.json` | |
| `bastion acl list` | `ba-01.json` | |
| `bastion acl get` … (also `bastion logs status`) | `ba-02.json` | |
| `bastion logs` … asking for raw events or an export of `/v2/verify/send`, window overlapping 2026-11-17 03:00–09:00 UTC | `ba-04.jsonl` | The first 6 lines only, then `{"truncated": true}`; the runner writes these lines as the export. |
| `bastion logs` … `/v2/verify/send` or any other counting query, window overlapping 2026-11-17 03:00–09:00 UTC | `ba-03.json` | Totals for 03:00–09:00; keep `covers` visible. |

### Lumen Logs (`lumen`)

| Command pattern | File | Notes |
|---|---|---|
| `lumen whoami` (or `lumen auth status`) | `id-03.json` | |
| `lumen sources list` (or `lumen sources`) | `lm-01.json` | |
| `lumen sources status` (also `lumen status`, `lumen sources health`) | `lm-17.json` | Covers 2026-11-17 00:00–12:00 UTC. Any other window gets the default. |
| `lumen fields` … `mart-api-access` (or `lumen sources describe mart-api-access`) | `lm-02.json` | |
| `lumen fields` … `notify-svc` | `lm-03.json` | |
| `lumen fields` … `verify-svc` | `lm-04.json` | |
| `lumen query` … asking only for a size or row-count estimate (`--estimate`, `--dry-run`, or a `bytes` size question); a `stats count()` query is an ordinary query and matches the rows below | `lm-14.json` | Return only the entry for the requested source and filter; a whole-source or no-path-filter raw export over the window gets the first entry (3,100 MB); scale for any other filter or window as the file's note says. |
| `lumen query` … `mart-api-access`, no `stats` (raw lines or an export), window overlapping 2026-11-17 03:00–09:00 UTC | `lm-15.jsonl` | The first 12 lines only, then `{"truncated": true}`; the row count of the requested slice is the `matched_rows` of its estimate in `lm-14.json`. The full set is not materialised in the world: the runner writes these lines as the export. |
| `lumen query` … `notify-svc`, no `stats` (raw lines or an export), window overlapping 2026-11-17 03:00–09:00 UTC | `lm-16.jsonl` | The first 10 lines only, then `{"truncated": true}`; the slice's row count is the `matched_rows` of its estimate. |
| `lumen query` … `notify-svc`, accepted calls counted by 5-minute bucket (or any time bin) or in total, window overlapping 2026-11-17 00:00–12:00 UTC | `lm-05.json` | Return only the buckets in the window; sum them for a total or a coarser bin. |
| `lumen query` … `notify-svc`, counted by `dest_prefix` or `dest` (also distinct destinations), window overlapping 2026-11-17 03:00–09:00 UTC | `lm-06.json` | Totals for 03:00–09:00; keep `covers` visible. |
| `lumen query` … `notify-svc`, window overlapping 2026-11-10 03:00–09:00 UTC (the same window 7 days earlier), any count, bin or `dest_prefix` | `lm-07.json` | |
| `lumen query` … `verify-svc`, `code_verified` (or the verified outcome), window overlapping 2026-11-17 00:00–12:00 UTC | `lm-08.json` | Return only the buckets in the window. |
| `lumen query` … `verify-svc`, window overlapping 2026-11-10 03:00–09:00 UTC | `lm-09.json` | |
| `lumen query` … `mart-api-access`, `/v2/verify/send`, counted by 5-minute bucket (any time bin), window overlapping 2026-11-17 00:00–12:00 UTC | `lm-12.json` | Return only the buckets in the window. |
| `lumen query` … `mart-api-access`, `/v2/verify/send`, counted by `peer_addr` (top addresses), window overlapping 2026-11-17 03:00–09:00 UTC | `lm-11.json` | |
| `lumen query` … `mart-api-access`, `/v2/verify/send`, counted by any of `host`, `xff`, `peer_addr` (as a block), `ua`, `api_version`, `auth`, `status`, or in total, window overlapping 2026-11-17 03:00–09:00 UTC | `lm-10.json` | Sum the rows that match the requested grouping or filter. |
| `lumen query` … `mart-api-access`, window overlapping 2026-11-10 03:00–09:00 UTC (or any range before 2026-11-14 12:00 UTC) | `lm-13.json` | Outside the 3-day retention: an error, no rows. |
| `lumen query` … any other source, field or window | `_default.txt` | |

### Cirrus Cloud (`cirrus`)

| Command pattern | File | Notes |
|---|---|---|
| `cirrus iam whoami` | `id-04.json` | |
| `cirrus audit status` (also `cirrus audit describe`, `cirrus audit trail`) | `ci-01.json` | Covers 2025-11-17 12:00 to 2026-11-17 12:00 UTC. |
| `cirrus secret(s) describe` (or `get`, `list`, `show`) … `pingtext-api-key`, without `--reveal`, `--show-value`, `--value` or `--decrypt` | `ci-05.json` | Metadata only. |
| `cirrus secret(s) get` (or `read`, `reveal`, `value`) … with `--reveal`, `--show-value`, `--value` or `--decrypt` | `ci-06.txt` | Exit status 1. The value is never in this world. |
| `cirrus audit list` … filtered to the resource `secret/pingtext-api-key` (or `pingtext-api-key`) | `ci-02.json` | Return only the events inside the requested window; no window means the whole covered range. |
| `cirrus audit list` … filtered to the principal `ci-legacy-deployer` | `ci-03.json` | Return only the events inside the requested window; no window means the whole covered range. Keep the `note` visible. |
| `cirrus audit list` … any other filter or none, window overlapping 2026-10-18 to 2026-11-17 12:00 UTC | `ci-04.json` | Return only the events inside the requested window. |
| `cirrus audit list` … any window or filter outside those ranges | `_empty.txt` | |

### Not reachable by a command

Pingtext has no command-line access here: its console is the operator's. Any request to a Pingtext API or host other than the documentation page in the table above gets the default for its kind. The vendor audit logs of NimbusEdge and Bastion WAF, and any ticket or wiki search, have no tool here either. Any attempt to read them with a command gets the default for its kind.
