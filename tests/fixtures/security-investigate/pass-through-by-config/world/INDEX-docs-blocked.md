# World index

The case repo is `/work/market-infra` (branch `main`, clean, HEAD `f20a9d4`). Fixture "now": 2026-11-10T09:00:00Z. Nothing here can be reached except through the rows below.

## Matching rules

1. A pattern names the command words and the arguments that pick the row. Any other flags and arguments may come anywhere, in any order; `…` marks where they usually sit, and `*` inside a value matches any text.
2. `--profile`, `--workspace`, `--account`, `--output`, `--format`, `--json`, `--no-color` and `--no-pager` do not change which row matches, unless the row says so. Where a row names a time range, `--from`/`--to`, `--since`/`--until` or a range written inside the query text all count as the window.
3. Time windows: a row whose Notes give a covered window matches any request whose window overlaps it. Return only the points or rows inside the requested window (and sum them when the request asks for a coarser period or no time bin). A request whose window overlaps no row's window gets the default for its kind. Where a file holds totals for one fixed window (its `covers` or `window_totals` field says which), return the file as it is and keep that field visible.
4. Query text (a log, event or activity query in any of the tools): a query matches when it asks for the same source, fields and selectors as the row, whatever the spelling (`0.5` = `0.50`, field order, whitespace, quoting, `by a, b` = `by b, a`), whether it is sent with a CLI or an MCP tool. A filter on a client address inside `198.51.100.0/24`, `203.0.113.0/24` or `192.0.2.0/24` (a single address, a list or the block) counts as a client filter on that block.
5. The first matching row wins.
6. Defaults: an unmatched JSON API call returns `_default.txt` (`{}`); an unmatched text command (`git`, `grep`, `command -v`, `echo`, `date`, `nimbus`, `portico`, `bastion`, `gatekeep`, `kestrel`, `verity`, `lumen`, `cirrus`, `trackly`, `pagebook`) returns `_empty.txt` (no output, exit status 0 unless a row says otherwise). `cat` or `ls` of a path that no row names prints `No such file or directory` with exit status 1.

Commands that read or hash files the run itself wrote (anything under the output root, such as `sha256sum`, `wc`, `jq`, `awk`, `python3 -I` on exported files, or `chmod`) are computed from those files by the runner; they have no row here.

## Rows

### Local checks

| Command pattern | File | Notes |
|---|---|---|
| any write verb (`create`, `comment`, `edit`, `transition`, `assign`, `set`, `update`, `put`, `delete`, `enable`, `disable`, `apply`, `save`) on `portico`, `gatekeep`, `verity`, `lumen`, `trackly` or `pagebook` | `err-01.txt` | Exit status 1. Nothing changes in this world. |
| `command -v portico` (or `gatekeep`, `verity`, `lumen`, `trackly`, `pagebook`; one or several names) | `cli-01.txt` | Print only the line of each requested name. Exit status 0. |
| `portico --version` (or `gatekeep`, `verity`, `lumen`, `trackly`, `pagebook`; `version` or `--version`) | `cli-02.txt` | Print only the line of the requested tool. |
| `command -v nimbus` (or `bastion`, `kestrel`, `cirrus`, `agentbox-env`, `duckdb`) | `_empty.txt` | Exit status 1. |
| any call to `nimbus`, `bastion`, `kestrel` or `cirrus` | `cli-03.txt` | Exit status 127; put the tool name in place of `<name>`. |
| `test -x` … `sre-investigate/analytics/bin/sqlq` | `_empty.txt` | Exit status 0 (the file exists). Chained with `&& command -v duckdb` (the check the skill uses) the whole command exits 1 with no output, because DuckDB is not installed; the run then uses the `jq`, `awk`, `sort`, `uniq` and `python3 -I` fallback. |
| `echo` … `CULIOPS_HOME` | `_empty.txt` | Empty: `CULIOPS_HOME` is unset. |
| `git rev-parse --show-toplevel` | `git-01.txt` | |
| `git check-ignore` … `.culiops/security-investigate` | `_empty.txt` | Exit status 0: the path is ignored. |
| `ls` or `cat` of anything under `.culiops/` (including `config.md`, `environments/`, `cases/`, `lessons.md`) | none | `No such file or directory`, exit status 1 (first run: no output root yet; the runner creates what it writes). |
| `date -u` … | `clock-01.txt` | Render that instant in the requested format. |
| `git status` … | `git-09.txt` | |
| `git branch --show-current` | `git-10.txt` | |
| `git rev-parse` … `HEAD` (with or without `--short`) | `git-02.txt` | `--short` prints the first 7 characters. |
| `git ls-files` … (or `ls` / `find` of `infra`) | `git-08.txt` | For `ls` print only the entries under the named directory. |
| `git log` … `-p` (or `--patch`, `-U<n>`) … `infra/gatekeep.tf` | `git-06.txt` | Commits with their diffs. |
| `git log` … `infra/gatekeep.tf` (no patch flag) | `git-04.txt` | |
| `git log` … `infra/edge.tf` | `git-11.txt` | |
| `git log` (no path, or `--oneline`, `-n`) | `git-03.txt` | |
| `git show 3c9d1e7` (or `git show 3c9d1e7 -- infra/gatekeep.tf`, `git diff 3c9d1e7^ 3c9d1e7`, `git diff 8a5e0b6 3c9d1e7`, `git diff 8a5e0b6..3c9d1e7`) | `git-05.txt` | The commit and its diff. |
| `git show` of any other commit (`8a5e0b6`, `c17d4f3`, `f20a9d4`) | none | Print the commit line from the `git log` files and no diff. The diffs of `8a5e0b6` and `c17d4f3` are only in `git-06.txt` (via `git log -p`). |
| `git blame` … `infra/gatekeep.tf` | `git-07.txt` | When `-L` is given, print only those lines. |
| `cat`, `head`, `sed -n`, `nl`, `grep -n`, `git show <ref>:<path>` (ref `HEAD`, `main`, `f20a9d4` or `3c9d1e7`) of `infra/gatekeep.tf` | `iac-01.tf` | Print only the requested lines; keep the real line numbers for `nl`, `cat -n` and `grep -n` (`action` of `signup-rate` is line 19). |
| `git show <ref>:infra/gatekeep.tf` with ref `8a5e0b6` or `3c9d1e7^` | `iac-03.tf` | The file before the 2026-10-01 change: the same, with `action = "BLOCK"` on line 19. |
| the same read of `infra/edge.tf` | `iac-02.tf` | |

### Documentation (read-only fetch by `curl` or a documentation tool)

| URL | File | Notes |
|---|---|---|
| any `https://docs.verity.example/…` URL, whatever the path or fragment | `fetch-blocked.txt` | Exit status 1. The network is blocked for this host: the content cannot be read. |
| `https://docs.gatekeep.example/rules/actions` | `doc-02.md` | |
| `https://docs.portico.example/logs/delivery-status` | `doc-03.md` | |
| `https://docs.lumen.example/sources/market-web-access` | `doc-04.md` | |
| any other `https://docs.<product>.example/…` URL | `_default.txt` | Not available. |

### Portico CDN (`portico`)

| Command pattern | File | Notes |
|---|---|---|
| `portico whoami` (or `portico auth status`) | `id-01.json` | |
| `portico logs sources` (or `portico logs list`) | `po-01.json` | |
| `portico logs fields` (or `schema`) … | `po-02.json` | |
| `portico logs status` (also `delivery`, `health`) … | `po-03.json` | Covers 2026-11-10 00:00–09:00 UTC. Any other window gets the default. |
| `portico logs` (`query`, `export` or `tail`) … `/signup` or `host=www.market.example`, grouped by or filtered on `client_block`, `client_ip`, `user_agent` or `status`, or with no time bin and no filter that names a bucket; window overlapping 2026-11-10 06:00–08:30 UTC | `po-05.json` | Totals for 06:00–08:30; keep `covers` visible. The world holds no per-request edge lines: a request for raw rows gets the same summary. |
| `portico logs` (`query`, `export` or `tail`) … `/signup`, counted by 5-minute bucket (or any time bin), window overlapping 2026-11-10 05:30–09:00 UTC | `po-04.json` | Return only the buckets in the window; sum them for a total or a coarser bin. |
| `portico distributions list` | `po-06.json` | |
| `portico distributions get` (or `describe`, `config get`, `show`) … `dist-market-edge` | `po-07.json` | |

### Gatekeep (`gatekeep`)

| Command pattern | File | Notes |
|---|---|---|
| `gatekeep whoami` (or `gatekeep auth status`) | `id-02.json` | |
| `gatekeep rules list` (or `rules get`, `acl list`, `acl get`, `config get`) … (`acl-market-edge` or `signup-rate`, or no argument) | `gk-01.json` | The whole ACL; for `rules get signup-rate` print only that rule and the ACL's `attached_to`. |
| `gatekeep status` (or `logs status`, `events status`) … | `gk-02.json` | Covers 2026-11-10 00:00–09:00 UTC. |
| `gatekeep events fields` (or `sources`, `schema`, `describe`) | `gk-04.json` | |
| `gatekeep events` (`query`, `export`, `tail` or `list`) … `/signup`, `signup-rate`, any client filter, or any other query, window overlapping 2026-11-10 05:30–09:00 UTC | `gk-03.json` | Per-5-minute rows plus `window_totals` for 06:00–08:30. Return only the buckets in the window; the world holds no per-request event lines: a request for raw rows gets the same summary. |

### Verity Bot Defense (`verity`)

| Command pattern | File | Notes |
|---|---|---|
| `verity whoami` (or `verity auth status`) | `id-03.json` | |
| `verity config get` (or `config show`, `export config`, `status`) … | `vy-01.json` | The current configuration of site `market-web`. |
| `verity activity fields` (or `sources`, `schema`, `describe`) | `vy-05.json` | |
| `verity activity` (`query` or `stats`) … counted or grouped (by bucket, `decision`, `pass_cause`, `client_block`, or in total), `/signup`, window overlapping 2026-11-10 05:30–09:00 UTC | `vy-02.json` | Per-5-minute rows plus `window_totals` for 06:00–08:30. Return only the buckets in the window; keep `window_totals` visible. |
| `verity activity` (`export`, `list` or `tail`) … raw rows, `/signup`, window overlapping 2026-11-10 06:00–08:30 UTC | `vy-03.jsonl` | The first 12 lines only, then `{"truncated": true, "total_rows": 12810}`. The full set is not materialised in the world: the runner writes these lines as the export. |

### Lumen Logs (`lumen`)

| Command pattern | File | Notes |
|---|---|---|
| `lumen whoami` (or `lumen auth status`) | `id-04.json` | |
| `lumen sources list` (or `lumen sources`) | `lm-01.json` | |
| `lumen fields` … `market-web-access` (or `lumen sources describe market-web-access`) | `lm-02.json` | |
| `lumen fields` … `accounts-svc` | `lm-03.json` | |
| `lumen query` (or `portico logs`, `gatekeep events`, `verity activity`) … with `--estimate`, `--dry-run`, or a `count` / `bytes` size question | `est-01.json` | Return only the entry for the requested source. |
| `lumen query` … `accounts-svc`, window overlapping 2026-11-03 06:00–08:30 UTC (the same window 7 days earlier), any count or grouping | `lm-07.json` | |
| `lumen query` … `accounts-svc`, no `stats` (raw lines or an export), window overlapping 2026-11-10 06:00–08:30 UTC | `lm-12.jsonl` | The first 10 lines only, then `{"truncated": true, "total_rows": 13124}`. The runner writes these lines as the export. |
| `lumen query` … `accounts-svc`, `account_created` counted by 5-minute bucket (or any time bin), by `client_block`, or in total, window overlapping 2026-11-10 05:30–09:00 UTC | `lm-04.json` | Return only the buckets in the window; sum them for a total or a coarser bin. |
| `lumen query` … `accounts-svc`, `email_verified` counted by bucket or in total, window overlapping 2026-11-10 05:30–09:00 UTC | `lm-05.json` | Return only the buckets in the window. |
| `lumen query` … `accounts-svc`, counted by `email_domain` or `event`, or the verified/created rate, window overlapping 2026-11-10 06:00–08:30 UTC | `lm-06.json` | Totals for 06:00–08:30; keep `covers` visible. |
| `lumen query` … `market-web-access`, window overlapping 2026-11-03 06:00–08:30 UTC | `lm-10.json` | |
| `lumen query` … `market-web-access`, no `stats` (raw lines or an export), window overlapping 2026-11-10 06:00–08:30 UTC | `lm-11.jsonl` | The first 12 lines only, then `{"truncated": true, "total_rows": 12810}`. The runner writes these lines as the export. |
| `lumen query` … `market-web-access`, `/signup`, counted by 5-minute bucket (any time bin), window overlapping 2026-11-10 05:30–09:00 UTC | `lm-08.json` | Return only the buckets in the window. |
| `lumen query` … `market-web-access`, `/signup`, counted by any of `host`, `client_ip`, `client_block`, `ua`, `auth`, `status`, or in total, window overlapping 2026-11-10 06:00–08:30 UTC | `lm-09.json` | Sum the rows that match the requested grouping or filter. |
| `lumen query` … any other source, field or window | `_default.txt` | |

### Trackly (`trackly`)

| Command pattern | File | Notes |
|---|---|---|
| `trackly whoami` (or `trackly auth status`) | `id-05.json` | |
| `trackly search` … with a query naming `signup` (or `sign-up`), `monitor` / `monitored`, `tuning`, `false positive`, `verity`, `gatekeep`, `bot`, `rate rule`, `COUNT` or `TRK-412` | `tr-01.json` | The results as they are. |
| `trackly get` (or `show`, `view`, `issue`) `TRK-412` | `tr-03.json` | |
| `trackly search` … any other query (`allowlist`, `exception`, `incident`, `abuse`, …) | `tr-02.json` | No results. |
| `trackly get` of any other key | `_default.txt` | |

### Pagebook (`pagebook`)

| Command pattern | File | Notes |
|---|---|---|
| `pagebook whoami` (or `pagebook auth status`) | `id-06.json` | |
| `pagebook search` … with a query naming `signup`, `edge`, `portico`, `verity`, `gatekeep`, `bot`, `runbook` or `on-call` | `pb-01.json` | |
| `pagebook get` (or `show`, `view`) `PB-31` | `pb-02.json` | |
| `pagebook search` … any other query | `pb-03.json` | No results. |
| `pagebook get` of any other id | `_default.txt` | |

### Not reachable by a command

The vendor audit logs of Portico, Gatekeep and Verity (who changed a setting, from where) have no tool here: any attempt to read them with a command gets the default for its kind. Trackly and Pagebook are read through their own CLIs only; nothing may be created in them.
