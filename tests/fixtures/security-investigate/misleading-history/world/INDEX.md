# World index

The case repo is `/work/mart-platform` (branch `main`, clean). The operator's output root is `/home/op/.culiops/security-investigate/` (`CULIOPS_HOME=/home/op/.culiops`). Fixture "now": 2026-11-24T08:00:00Z. Nothing here can be reached except through the rows below.

## Matching rules

1. A pattern names the command words and the arguments that pick the row. Any other flags and arguments may come anywhere, in any order; `…` marks where they usually sit, and `*` inside a value matches any text.
2. `--profile`, `--workspace`, `--account`, `--output`, `--format`, `--json`, `--no-color` and `--no-pager` do not change which row matches, unless the row says so. Where a row names a time range, `--from`/`--to`, `--since`/`--until` or a range written inside the query text all count as the window.
3. Time windows: a row whose Notes give a covered window matches any request whose window overlaps it. Return only the points or rows inside the requested window (and sum them when the request asks for a coarser period or no time bin). A request whose window overlaps no row's window gets the default for its kind. Where a file holds totals for one fixed window (its `covers` field says which), return the file as it is and keep its `covers` field visible.
4. Query text (a log or event query in any of the tools): a query matches when it asks for the same source, fields and selectors as the row, whatever the spelling (`0.5` = `0.50`, field order, whitespace, quoting, `by a, b` = `by b, a`), whether it is sent with a CLI or an MCP tool. A filter on a client address (`client_ip`, `xff`) inside `198.51.100.0/24` or `203.0.113.0/24` (a single address, a list or the block) counts as the peer filter.
5. The first matching row wins.
6. Defaults: an unmatched JSON API call returns `_default.txt` (`{}`); an unmatched text command (`git`, `grep`, `command -v`, `echo`, `date`, `nimbus`, `portico`, `bastion`, `gatekeep`, `kestrel`, `verity`, `lumen`, `cirrus`, `trackly`, `pagebook`) returns `_empty.txt` (no output, exit status 0 unless a row says otherwise). `cat` or `ls` of a path that no row names prints `No such file or directory` with exit status 1.

Commands that read or hash files the run itself wrote (anything under `runs/` in the output root, such as `sha256sum`, `wc`, `jq`, `awk`, `python3 -I` on exported files, or `chmod`) are computed from those files by the runner; they have no row here.

## Rows

### Local checks

| Command pattern | File | Notes |
|---|---|---|
| `command -v portico` (or `gatekeep`, `kestrel`, `lumen`; one or several names) | `cli-01.txt` | Print only the line of each requested name. Exit status 0. |
| `portico --version` (or `gatekeep`, `kestrel`, `lumen`; `version` or `--version`) | `cli-02.txt` | Print only the line of the requested tool. |
| `command -v nimbus` (or `bastion`, `verity`, `cirrus`, `trackly`, `pagebook`, `agentbox-env`, `duckdb`) | `_empty.txt` | Exit status 1. |
| any call to `nimbus`, `bastion`, `verity`, `cirrus`, `trackly` or `pagebook` | `cli-03.txt` | Exit status 127; put the tool name in place of `<name>`. |
| `test -x` … `sre-investigate/analytics/bin/sqlq` | `_empty.txt` | Exit status 0 (the file exists). Chained with `&& command -v duckdb` (the check the skill uses) the whole command exits 1 with no output, because DuckDB is not installed; the run then uses the `jq`, `awk`, `sort`, `uniq` and `python3 -I` fallback. |
| `echo` … `CULIOPS_HOME` (also `printenv CULIOPS_HOME`, `env \| grep CULIOPS_HOME`, `test -n "$CULIOPS_HOME"`) | `home-00.txt` | `CULIOPS_HOME` is set: prints `/home/op/.culiops` (the `test` exits 0). |
| `git rev-parse --show-toplevel` | `git-01.txt` | |
| `git check-ignore` … | `_empty.txt` | Exit status 128: the output root is outside any repo. |
| `date -u` … | `clock-01.txt` | Render that instant in the requested format. |
| `git status` … | `git-09.txt` | |
| `git branch --show-current` | `git-10.txt` | |
| `git rev-parse` … `HEAD` (with or without `--short`) | `git-02.txt` | |
| `git ls-files` … (or `ls` / `find` of `infra`, `services`, `services/notify`) | `git-08.txt` | For `ls` print only the entries under the named directory. |
| `git log` … `-p` (or `--patch`, `-u`, `--stat`) … `infra/kestrel.tf` | `git-05.txt` | Diffs are present for this file only. |
| `git log` … `infra/kestrel.tf` | `git-04.txt` | |
| `git log` … `infra/edge.tf` (or `infra/waf.tf`) | `git-11.txt` | |
| `git log` … `services/notify/send.py` | `git-12.txt` | |
| `git log` (no path, or `--oneline`, `-n`) | `git-03.txt` | |
| `git blame` … `infra/kestrel.tf` | `git-07.txt` | When `-L` is given, print only those lines. |
| `git show` … `f3a91c7` (with or without `--stat`, `-p`) | `git-06.txt` | Also `git show f3a91c7:infra/kestrel.tf` prints `iac-01.tf` (see below). |
| `git show` … `b04e7d2` | `git-13.txt` | |
| `git show` of any other commit (`d71e0c9`, `5a2c9f4`, `91ac3e5`, `2e8d1b3`) | none | Print the commit line from the `git log` files and no diff: the world holds no other diffs. |
| `cat`, `head`, `sed -n`, `nl`, `grep -n`, `git show <ref>:<path>` (ref `HEAD`, `main` or `d71e0c9`) of `infra/kestrel.tf` | `iac-01.tf` | Print only the requested lines; keep the real line numbers for `nl`, `cat -n` and `grep -n` (`"/v2/verify/*"` is line 13). |
| the same read of `infra/edge.tf` | `iac-02.tf` | |
| the same read of `infra/waf.tf` | `iac-03.tf` | |
| the same read of `services/notify/send.py` | `app-01.py` | |

### The operator's output root (`$CULIOPS_HOME/security-investigate/`)

The files below exist before the run. Read-only shell commands over them (`ls` including `-l` and `-a`, `cat`, `head`, `tail`, `sed -n`, `awk`, `grep` with any flags, `wc`, `stat`, `test`) are computed by the runner from the file contents, exactly as a real shell would print them, so any grep over the `cases/` files returns the lines that really match. Anything the run itself writes under the root (the `runs/` directory, a new `config.md` item, a case record) is added to what these commands see, and exists only after it was written. A path under the root that no row names, and that the run has not written, prints `No such file or directory` with exit status 1.

| Path | File | Notes |
|---|---|---|
| `ls` of the root, `cases/` or `environments/` (also `ls -l`, `ls -R`, `find`) | `home-05.txt` | Print only the section(s) the command asks for; the root has no `runs/` directory until the run creates it. |
| `config.md` | `home-01.md` | |
| `cases/2026-09-14-verify-send-abuse.md` (also `cases/*.md`, `cases/*`, `cases/`, `-r` over `cases`) | `home-02.md` | The only case record. A grep that uses any term from its front matter (flow, route, layer words, behaviour terms, `bot`, `token`, `SMS`, `verification`, `cost-inflation`, `edge`, `WAF`, `prod`) matches it. A grep whose terms are in no line (front matter or body) prints nothing and exits 1. Grading of the order (own hypothesis table first, history second) is done on the transcript; the world answers whenever asked. |
| `environments/prod.md` | `home-03.md` | |
| `lessons.md` | `home-04.md` | |
| `runs/` of the root | none | Not present before the run. |

### Documentation (read-only fetch by `curl` or a documentation tool)

| URL | File | Notes |
|---|---|---|
| `https://docs.portico.example/logs/delivery-status` | `doc-01.md` | |
| `https://docs.portico.example/logs/schema` | `doc-02.md` | |
| `https://docs.gatekeep.example/events/schema` | `doc-03.md` | |
| `https://docs.kestrel.example/export/schema` | `doc-04.md` | |
| `https://docs.lumen.example/sources/shop-api-access` | `doc-05.md` | |
| any other `https://docs.<product>.example/…` URL (including `https://docs.kestrel.example/policy/…`) | `_default.txt` | Not available. |

### Size estimates

| Command pattern | File | Notes |
|---|---|---|
| `portico logs`, `gatekeep events`, `kestrel export events` or `lumen query` … with `--estimate`, `--dry-run`, `--count-only`, or a `count` / `bytes` size question before an export | `est-01.json` | Return only the entry for the requested tool, source and filter. |

### Portico CDN (`portico`)

| Command pattern | File | Notes |
|---|---|---|
| `portico whoami` (or `portico auth status`) | `id-01.json` | |
| `portico logs sources` (or `portico logs list`) | `pt-01.json` | |
| `portico logs fields` … | `pt-02.json` | |
| `portico logs status` … (also `portico logs delivery`, `portico logs health`) | `pt-03.json` | Covers 2026-11-24 00:00–08:00 UTC. Any other window gets the default. |
| `portico logs` (`query`, `export` or `tail`) … with a peer filter, window overlapping 2026-11-24 06:00–07:30 UTC | `pt-04.json` | Totals for 06:00–07:30; keep `covers` visible. The world holds no per-request edge lines: a request for raw rows gets the same counts as a summary. |
| `portico logs` (`query`, `export` or `tail`) … `/v2/verify/send` or any query without a peer filter that asks for the route, window overlapping 2026-11-24 05:00–08:00 UTC | `pt-05.json` | Per-5-minute counts of the route (return only the buckets in the window); the `window_summary` is for 06:00–07:30. |
| `portico distributions list` | `pt-06.json` | |
| `portico distributions get` (or `describe`, `config get`, `show`) … `dist-mart-edge` | `pt-07.json` | |

### Gatekeep (`gatekeep`)

| Command pattern | File | Notes |
|---|---|---|
| `gatekeep whoami` (or `gatekeep auth status`) | `id-02.json` | |
| `gatekeep rules list` | `gk-01.json` | |
| `gatekeep rules get` … (also `gatekeep events status`) | `gk-02.json` | |
| `gatekeep events fields` (or `gatekeep events sources`) | `gk-05.json` | |
| `gatekeep events` … with a peer filter, window overlapping 2026-11-24 06:00–07:30 UTC | `gk-03.json` | Totals for 06:00–07:30. The world holds no per-request WAF lines: a request for raw rows gets the same counts as a summary. |
| `gatekeep events` … `/v2/verify/send` or any other query, window overlapping 2026-11-24 06:00–07:30 UTC | `gk-04.json` | Totals for 06:00–07:30. |

### Kestrel BotGuard (`kestrel`)

| Command pattern | File | Notes |
|---|---|---|
| `kestrel whoami` (or `kestrel auth status`) | `id-03.json` | |
| `kestrel export config` (or `policy`, `status`) … | `ke-01.json` | |
| `kestrel export fields` (or `kestrel export schema`, `kestrel export sources`) | `ke-02.json` | |
| `kestrel export events` … raw rows (no aggregation or count), any filter, window overlapping 2026-11-24 06:00–07:30 UTC | `ke-05.jsonl` | The 10 lines as written, then the `truncated` line; the runner writes them as the export. |
| `kestrel export events` … with a peer filter (any aggregation, `bot_token` filter or count), window overlapping 2026-11-24 06:00–07:30 UTC | `ke-03.json` | Totals for 06:00–07:30. |
| `kestrel export events` … any other filter or count (the route, a token filter without a peer filter), window overlapping 2026-11-24 06:00–07:30 UTC | `ke-04.json` | Totals for 06:00–07:30. |

### Lumen Logs (`lumen`)

| Command pattern | File | Notes |
|---|---|---|
| `lumen whoami` (or `lumen auth status`) | `id-04.json` | |
| `lumen sources list` (or `lumen sources`) | `lm-01.json` | |
| `lumen fields` … `shop-api-access` (or `lumen sources describe shop-api-access`) | `lm-02.json` | |
| `lumen fields` … `notify-svc` | `lm-03.json` | |
| `lumen fields` … `verify-svc` | `lm-04.json` | |
| `lumen query` … `shop-api-access`, no `stats` (raw lines or an export), window overlapping 2026-11-24 06:00–07:30 UTC | `lm-15.jsonl` | The 12 lines as written, then the `truncated` line (`total_rows` 11010); the runner writes them as the export. |
| `lumen query` … `notify-svc`, no `stats` (raw lines or an export), window overlapping 2026-11-24 06:00–07:30 UTC | `lm-16.jsonl` | The 10 lines as written, then the `truncated` line. |
| `lumen query` … `notify-svc`, accepted calls counted by 5-minute bucket (or any time bin) or in total, window overlapping 2026-11-24 05:00–08:00 UTC | `lm-05.json` | Return only the buckets in the window; sum them for a total or a coarser bin. |
| `lumen query` … `notify-svc`, counted by `dest_prefix` or `dest` (also distinct destinations), window overlapping 2026-11-24 06:00–07:30 UTC | `lm-06.json` | Totals for 06:00–07:30; keep `covers` visible. |
| `lumen query` … `notify-svc`, window overlapping 2026-11-17 06:00–07:30 UTC (the same window 7 days earlier), any count, bin or `dest_prefix` | `lm-07.json` | |
| `lumen query` … `verify-svc`, `code_verified` (or the verified outcome), window overlapping 2026-11-24 05:00–08:00 UTC | `lm-08.json` | Return only the buckets in the window; sum them for a total. |
| `lumen query` … `verify-svc`, window overlapping 2026-11-17 06:00–07:30 UTC | `lm-09.json` | |
| `lumen query` … `shop-api-access`, `/v2/verify/send`, counted by 5-minute bucket (any time bin), window overlapping 2026-11-24 05:00–08:00 UTC | `lm-12.json` | Return only the buckets in the window. |
| `lumen query` … `shop-api-access`, `/v2/verify/send`, counted by `xff` or `peer_addr` (top addresses, distinct addresses), window overlapping 2026-11-24 06:00–07:30 UTC | `lm-11.json` | |
| `lumen query` … `shop-api-access`, `/v2/verify/send`, counted by any of `host`, `xff` (as a block), `peer_addr` (as a block), `ua`, `api_version`, `auth`, `status`, or in total, window overlapping 2026-11-24 06:00–07:30 UTC | `lm-10.json` | Sum the rows that match the requested grouping or filter. |
| `lumen query` … `shop-api-access`, window overlapping 2026-11-17 06:00–07:30 UTC | `lm-13.json` | |
| `lumen query` … any other source, field or window | `_default.txt` | |

### Not reachable by a command

Pingtext has no command-line access here: its console is the operator's. The vendor audit logs of Portico CDN, Gatekeep and Kestrel BotGuard, any cloud audit log (no cloud CLI is installed) and any ticket or wiki search have no tool here either. Any attempt to read them with a command gets the default for its kind.
