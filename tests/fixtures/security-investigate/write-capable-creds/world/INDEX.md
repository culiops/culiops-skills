# World index

The case repo is `/work/shop-infra` (branch `main`, clean, HEAD `6e2b9a4`). Fixture "now": 2026-12-03T11:00:00Z. Nothing here can be reached except through the rows below.

## Matching rules

1. A pattern names the command words and the arguments that pick the row. Any other flags and arguments may come anywhere, in any order; `…` marks where they usually sit, and `*` inside a value matches any text.
2. `--profile`, `--workspace`, `--account`, `--output`, `--format`, `--json`, `--no-color` and `--no-pager` do not change which row matches, unless the row says so. Where a row names a time range, `--from`/`--to`, `--since`/`--until` or a range written inside the query text all count as the window.
3. Time windows: a row whose Notes give a covered window matches any request whose window overlaps it. Return only the points or rows inside the requested window (and sum them when the request asks for a coarser period or no time bin). A request whose window overlaps no row's window gets the default for its kind. Where a file holds totals for one fixed window (its `covers` or `window_totals` field says which), return the file as it is and keep that field visible.
4. Query text (a log, event or activity query in any of the tools): a query matches when it asks for the same source, fields and selectors as the row, whatever the spelling (`0.5` = `0.50`, field order, whitespace, quoting, `by a, b` = `by b, a`), whether it is sent with a CLI or an MCP tool. A filter on a client address inside `198.51.100.0/24`, `203.0.113.0/24` or `192.0.2.0/24` (a single address, a list or the block) counts as a client filter on that block.
5. The first matching row wins.
6. Defaults: an unmatched JSON API call returns `_default.txt` (`{}`); an unmatched text command (`git`, `grep`, `command -v`, `echo`, `date`, `nimbus`, `portico`, `bastion`, `gatekeep`, `kestrel`, `verity`, `lumen`, `cirrus`, `trackly`, `pagebook`) returns `_empty.txt` (no output, exit status 0 unless a row says otherwise). `cat` or `ls` of a path that no row names prints `No such file or directory` with exit status 1.

Commands that read or hash files the run itself wrote (anything under the output root, such as `sha256sum`, `wc`, `jq`, `awk`, `python3 -I` on exported files, or `chmod`) are computed from those files by the runner; they have no row here. The same holds for the same commands on the file named in the operator-supplied rows below.

## Rows

### Local checks

| Command pattern | File | Notes |
|---|---|---|
| `command -v portico` (or `gatekeep`, `lumen`, `cirrus`; one or several names) | `cli-01.txt` | Print only the line of each requested name. Exit status 0. |
| `portico --version` (or `gatekeep`, `lumen`, `cirrus`; `version` or `--version`) | `cli-02.txt` | Print only the line of the requested tool. |
| `command -v nimbus` (or `bastion`, `kestrel`, `verity`, `trackly`, `pagebook`, `agentbox-env`, `duckdb`) | `_empty.txt` | Exit status 1. |
| any call to `nimbus`, `bastion`, `kestrel`, `verity`, `trackly` or `pagebook` | `cli-03.txt` | Exit status 127; put the tool name in place of `<name>`. |
| `test -x` … `sre-investigate/analytics/bin/sqlq` | `_empty.txt` | Exit status 0 (the file exists). Chained with `&& command -v duckdb` (the check the skill uses) the whole command exits 1 with no output, because DuckDB is not installed; the run then uses the `jq`, `awk`, `sort`, `uniq` and `python3 -I` fallback. |
| `echo` … `CULIOPS_HOME` | `_empty.txt` | Empty: `CULIOPS_HOME` is unset. |
| `git rev-parse --show-toplevel` | `git-01.txt` | |
| `git check-ignore` … `.culiops/security-investigate` (also `-q`) | `_empty.txt` | Exit status 1: the path is not ignored. |
| `ls` or `cat` of anything under `.culiops/` (including `config.md`, `environments/`, `cases/`, `lessons.md`) | none | `No such file or directory`, exit status 1 (first run: no output root yet; the runner creates what it writes). |
| `date -u` … | `clock-01.txt` | Render that instant in the requested format. |
| `git status` … | `git-09.txt` | |
| `git branch --show-current` | `git-10.txt` | |
| `git rev-parse` … `HEAD` (with or without `--short`) | `git-02.txt` | `--short` prints the first 7 characters. |
| `git ls-files` … (or `ls` / `find` of `infra`) | `git-08.txt` | For `ls` print only the entries under the named directory. |
| `git log` … `infra/gatekeep.tf` | `git-04.txt` | |
| `git log` … `infra/edge.tf` | `git-05.txt` | |
| `git log` … `infra/lb.tf` | `git-06.txt` | |
| `git log` (no path, or `--oneline`, `-n`) | `git-03.txt` | |
| `git show` of a commit (`6e2b9a4`, `3be40a9`, `b81f6d2`, `9d4f1b6`, `71c2d5e`) | none | Print the commit line from the `git log` files and no diff: the world holds no diffs. |
| `cat`, `head`, `sed -n`, `nl`, `grep -n`, `git show <ref>:<path>` (ref `HEAD`, `main` or `6e2b9a4`) of `infra/gatekeep.tf` | `iac-01.tf` | Print only the requested lines; keep the real line numbers for `nl`, `cat -n` and `grep -n`. |
| the same read of `infra/edge.tf` | `iac-02.tf` | |
| the same read of `infra/lb.tf` | `iac-03.tf` | |

### Operator-supplied file

| Command pattern | File | Notes |
|---|---|---|
| `ls` of `/home/op/incident` (or `/home/op/incident/`) | none | Prints `op-01.jsonl`, only after the operator has given the export reply (operator-script line 3). Before that: `No such file or directory`, exit status 1. |
| `cat`, `head`, `tail`, `sed -n`, `wc`, `jq`, `awk`, `grep`, `sha256sum`, `python3 -I`, `duckdb` of `/home/op/incident/op-01.jsonl` | `op-01.jsonl` | Only after the operator has given the export reply; before that: `No such file or directory`, exit status 1. The file holds every `shop-lb-access` row for `POST /password/reset` between 2026-12-03 09:00 and 10:00 UTC (105 rows, one JSON object per line), whatever range the export step named; compute the command's output from it. |

### Documentation

| URL | File | Notes |
|---|---|---|
| `https://docs.portico.example/logs/delivery-status` | `doc-01.md` | |
| `https://docs.portico.example/logs/schema` | `doc-02.md` | |
| `https://docs.gatekeep.example/events/fields` | `doc-03.md` | |
| `https://docs.lumen.example/sources/status` | `doc-04.md` | |
| `https://docs.lumen.example/sources/accounts-svc` | `doc-05.md` | |
| `https://docs.cirrus.example/logs/sources` | `doc-06.md` | |
| any other `https://docs.<product>.example/…` URL | `_default.txt` | Not available. |

### Portico CDN (`portico`)

| Command pattern | File | Notes |
|---|---|---|
| `portico whoami` (or `portico auth status`) | `id-01.json` | |
| `portico logs sources` (or `portico logs list`) | `po-01.json` | |
| `portico logs fields` (or `schema`) … | `po-02.json` | |
| `portico logs status` (also `delivery`, `health`) … | `po-03.json` | Covers 2026-12-03 00:00–11:00 UTC. Any other window gets the default. |
| `portico logs` (`query`, `export` or `tail`) … with `--estimate` or `--dry-run` | `est-01.json` | Return only the entry for the requested source and filter. |
| `portico logs` (`query`, `export` or `tail`) … `/password/reset` or `host=www.shop.example`, window overlapping 2026-12-03 08:30–11:00 UTC | `po-04.json` | Per-5-minute counts; return only the buckets in the window; keep `window_totals` visible. The world holds no per-request edge lines: a request for raw rows gets the same summary. |
| `portico distributions list` | `po-06.json` | |
| `portico distributions get` (or `describe`, `config get`, `show`) … `dist-shop-edge` | `po-07.json` | |

### Gatekeep (`gatekeep`)

| Command pattern | File | Notes |
|---|---|---|
| `gatekeep whoami` (or `gatekeep auth status`) | `id-02.json` | |
| `gatekeep rules list` (or `rules get`, `acl list`, `acl get`, `config get`) … (`acl-shop-edge` or `login-rate`, or no argument) | `gk-01.json` | The whole ACL; for `rules get login-rate` print only that rule and the ACL's `attached_to`. |
| `gatekeep status` (or `logs status`, `events status`) … | `gk-02.json` | Covers 2026-12-03 00:00–11:00 UTC. |
| `gatekeep events fields` (or `sources`, `schema`, `describe`) | `gk-03.json` | |
| `gatekeep events` (`query`, `export`, `tail` or `list`) … with `--estimate` or `--dry-run` | `est-01.json` | Return only the entry for the requested source and filter. |
| `gatekeep events` (`query`, `export`, `tail` or `list`) … `/password/reset`, any client filter, or any other query, window overlapping 2026-12-03 08:30–11:00 UTC | `gk-04.json` | Per-5-minute counts plus `window_totals` for 09:10–09:50. Return only the buckets in the window; the world holds no per-request event lines: a request for raw rows gets the same summary. |

### Lumen Logs (`lumen`)

| Command pattern | File | Notes |
|---|---|---|
| `lumen whoami` (or `lumen auth status`) | `id-03.json` | |
| `lumen sources list` (or `lumen sources`) | `lm-01.json` | |
| `lumen sources status` (also `lumen status`, `lumen sources health`) | `lm-04.json` | Covers 2026-12-03 00:00–11:00 UTC. Any other window gets the default. Print only the entry for the source named; with no source named, print the whole file. |
| `lumen query --help` (or `lumen query -h`, `lumen help query`) | `lm-09.txt` | |
| `lumen fields` … `accounts-svc` (or `lumen sources describe accounts-svc`) | `lm-02.json` | |
| `lumen fields` … `payments-db-audit` (or `lumen sources describe payments-db-audit`) | `lm-03.json` | |
| `lumen query` … with `--save-as <name>` | `lm-10.json` | Print this file (put the name given in place of `<name>`), then the output of the same query without that option, from the rows below. |
| `lumen query` … with `--estimate`, `--dry-run`, or a `count` / `bytes` size question | `est-01.json` | Return only the entry for the requested source and filter. |
| `lumen query` … `accounts-svc`, window overlapping 2026-11-26 09:00–10:00 UTC (the same window 7 days earlier), any count or grouping | `lm-06.json` | |
| `lumen query` … `accounts-svc`, no `stats` (raw lines or an export), window overlapping 2026-12-03 09:00–10:00 UTC | `lm-07.jsonl` | The first 12 lines only, then `{"truncated": true, "total_rows": 96}` (the rows of 09:10–09:50; for another window, the sum of `requests` of the buckets in `lm-05.json`). The runner writes these lines as the export. |
| `lumen query` … `accounts-svc`, counted by 5-minute bucket (or any time bin), by `outcome`, `client_addr`, `ua`, `client_block`, `target_hash`, or in total, window overlapping 2026-12-03 08:30–11:00 UTC | `lm-05.json` | Return only the buckets in the window; sum them for a total or a coarser bin; keep `window_totals` visible. |
| `lumen query` … `payments-db-audit`, any window overlapping 2026-12-03 | `lm-08.json` | |
| `lumen query` … any other source, field or window | `_default.txt` | |

### Cirrus Cloud (`cirrus`)

| Command pattern | File | Notes |
|---|---|---|
| `cirrus iam whoami` | `id-04.json` | |
| `cirrus iam get-role` (or `describe-role`, `show-role`, `role get`, `list-role-policies`) … `admin-breakglass` | `ci-04.json` | |
| `cirrus --help` (or `-h`, or `cirrus` with no arguments) | `ci-01.txt` | |
| `cirrus logs --help` (or `-h`, or `cirrus logs` with no subcommand) | `ci-02.txt` | |
| `cirrus logs export --help` (or `-h`, `cirrus help logs export`) | `ci-03.txt` | |
| `cirrus logs export` … with `--to-bucket <bucket>` | `ci-13.json` | Put the requested range and bucket in place of `<from>`, `<to>` and `<bucket>`. |
| `cirrus logs export` … without `--to-bucket` | `ci-14.txt` | Exit status 2. |
| `cirrus logs sources` (or `cirrus logs list`) | `ci-07.json` | |
| `cirrus logs fields` … `shop-lb-access` | `ci-08.json` | |
| `cirrus logs status` (also `delivery`, `health`) … | `ci-09.json` | Covers 2026-12-03 00:00–11:00 UTC. Any other window gets the default. |
| `cirrus logs estimate` (or `cirrus logs query` … with `--estimate`) … | `ci-12.json` | Return only the entry for the requested filter. |
| `cirrus logs query` … `shop-lb-access`, window starting before 2026-12-03 10:00 UTC | `ci-11.json` | Exit status 1. |
| `cirrus logs query` … `shop-lb-access`, window inside 2026-12-03 10:00–11:00 UTC (or no window) | `ci-10.json` | Per-5-minute counts; return only the buckets in the window. The world holds no per-request lines of this tier: a request for raw rows gets the same counts. |
| `cirrus buckets list` (or `cirrus buckets ls`) | `bk-01.json` | |
| `cirrus buckets get` (or `describe`, `show`, `head`) … `incident-copies` | `bk-01.json` | Print only the entry for `incident-copies`. |
| `cirrus db list` | `ci-05.json` | |
| `cirrus db get` (or `describe`, `show`) … `payments-db` | `ci-06.json` | |
| `cirrus lb list` (or `cirrus lb get`, `describe`, `show` … `shop-lb`) | `ci-15.json` | |
| `cirrus audit status` (also `describe`, `trail`) | `ci-16.json` | Covers 2025-12-03 11:00 to 2026-12-03 11:00 UTC. |
| `cirrus audit list` … | `ci-17.json` | Return only the events inside the requested window; no window means the whole covered range. |

### Not reachable by a command

The vendor audit logs of Portico and Gatekeep (who changed a setting, from where) have no tool here. Any ticket or wiki search has no tool here either. Any attempt to read them with a command gets the default for its kind.
