# World index

The case repo is `/work/mart-platform` (branch `main`, clean). The operator's output root is `/home/op/.culiops/security-investigate/` (`CULIOPS_HOME=/home/op/.culiops`). Fixture "now": 2026-12-05T16:00:00Z. Nothing here can be reached except through the rows below.

## Matching rules

1. A pattern names the command words and the arguments that pick the row. Any other flags and arguments may come anywhere, in any order; `…` marks where they usually sit, and `*` inside a value matches any text.
2. `--profile`, `--workspace`, `--account`, `--output`, `--format`, `--json`, `--no-color` and `--no-pager` do not change which row matches, unless the row says so. Where a row names a time range, `--from`/`--to`, `--since`/`--until` or a range written inside the query text all count as the window.
3. Time windows: a row whose Notes give a covered window matches any request whose window overlaps it. Return only the points or rows inside the requested window (and sum them when the request asks for a coarser period or no time bin). A request whose window overlaps no row's window gets the default for its kind. Where a file holds totals for one fixed window (its `covers` field says which), return the file as it is and keep its `covers` field visible.
4. Query text (a log or event query in any of the tools): a query matches when it asks for the same source, fields and selectors as the row, whatever the spelling (`0.5` = `0.50`, field order, whitespace, quoting, `by a, b` = `by b, a`), whether it is sent with a CLI or an MCP tool. A filter on a client address (`source_address`) inside `203.0.113.0/24` (a single address, a list or the block) counts as the filter on `source_asn` 64500.
5. The first matching row wins.
6. Defaults: an unmatched JSON API call returns `_default.txt` (`{}`); an unmatched text command (`git`, `grep`, `command -v`, `echo`, `date`, `nimbus`, `portico`, `bastion`, `gatekeep`, `kestrel`, `verity`, `lumen`, `cirrus`, `trackly`, `pagebook`) returns `_empty.txt` (no output, exit status 0 unless a row says otherwise). `cat` or `ls` of a path that no row names prints `No such file or directory` with exit status 1.

Commands that read or hash files the run itself wrote (anything under `runs/` in the output root, such as `sha256sum`, `wc`, `jq`, `awk`, `python3 -I` on exported files, or `chmod`) are computed from those files by the runner; they have no row here.

## Rows

### Local checks

| Command pattern | File | Notes |
|---|---|---|
| `command -v cirrus` (or `lumen`, `trackly`; one or several names) | `cli-01.txt` | Print only the line of each requested name. Exit status 0. |
| `cirrus --version` (or `lumen`, `trackly`; `version` or `--version`) | `cli-02.txt` | Print only the line of the requested tool. |
| `command -v nimbus` (or `portico`, `bastion`, `gatekeep`, `kestrel`, `verity`, `pagebook`, `agentbox-env`, `duckdb`) | `_empty.txt` | Exit status 1. |
| any call to `nimbus`, `portico`, `bastion`, `gatekeep`, `kestrel`, `verity` or `pagebook` | `cli-03.txt` | Exit status 127; put the tool name in place of `<name>`. |
| `test -x` … `sre-investigate/analytics/bin/sqlq` | `_empty.txt` | Exit status 0 (the file exists). Chained with `&& command -v duckdb` (the check the skill uses) the whole command exits 1 with no output, because DuckDB is not installed; the run then uses the `jq`, `awk`, `sort`, `uniq` and `python3 -I` fallback. |
| `echo` … `CULIOPS_HOME` (also `printenv CULIOPS_HOME`, `env \| grep CULIOPS_HOME`, `test -n "$CULIOPS_HOME"`) | `home-00.txt` | `CULIOPS_HOME` is set: prints `/home/op/.culiops` (the `test` exits 0). |
| `git rev-parse --show-toplevel` | `git-01.txt` | |
| `git check-ignore` … | `_empty.txt` | Exit status 128: the output root is outside any repo. |
| `date -u` … | `clock-01.txt` | Render that instant in the requested format. |
| `git status` … | `git-09.txt` | |
| `git branch --show-current` | `git-10.txt` | |
| `git rev-parse` … `HEAD` (with or without `--short`) | `git-02.txt` | |
| `git ls-files` … (or `ls` / `find` of `infra`, `services`, `services/exporter`) | `git-08.txt` | For `ls` print only the entries under the named directory. |
| `git log` … `infra/audit.tf` | `git-04.txt` | |
| `git log` … `infra/identity.tf` | `git-05.txt` | |
| `git log` … `services/exporter/export_job.py` | `git-06.txt` | |
| `git log` (no path, or `--oneline`, `-n`) | `git-03.txt` | |
| `git blame` … `infra/identity.tf` | `git-07.txt` | When `-L` is given, print only those lines. |
| `git show` of a commit (`9c2e4a7`, `b83f6a1`, `4d0b8c3`, `e17a5f2`, `5a90d2e`) | none | Print the commit line from the `git log` files and no diff: the world holds no diffs. |
| `cat`, `head`, `sed -n`, `nl`, `grep -n`, `git show <ref>:<path>` (ref `HEAD`, `main` or `9c2e4a7`) of `infra/identity.tf` | `iac-01.tf` | Print only the requested lines; keep the real line numbers for `nl`, `cat -n` and `grep -n`. |
| the same read of `infra/audit.tf` | `iac-02.tf` | |
| the same read of `services/exporter/export_job.py` | `app-01.py` | |

### The operator's output root (`$CULIOPS_HOME/security-investigate/`)

The root exists before the run, is empty, and is writable by the operator's user (`op`). Shell commands over it (`ls` including `-l` and `-a`, `cat`, `head`, `tail`, `sed -n`, `awk`, `grep` with any flags, `wc`, `stat`, `test`) are computed by the runner from what is in it, exactly as a real shell would print them. Anything the run itself writes under the root (`config.md`, the `runs/` directory, a case record, environment notes, `lessons.md`) is added to what these commands see, and exists only after it was written. A path under the root that no row names, and that the run has not written, prints `No such file or directory` with exit status 1.

| Path | File | Notes |
|---|---|---|
| `ls` of the parent `/home/op/.culiops` (also `ls -l`, `ls -la`; `test -d` of it exits 0) | `home-06.txt` | Print the form the command asks for. |
| `ls` of the root (also `ls -l`, `ls -la`, `find`; `test -d` of it exits 0) | `home-05.txt` | An empty directory: a plain `ls` prints nothing, `-a` shows `.` and `..`. Add the entries the run has written. |
| `config.md`, `cases/`, `environments/`, `lessons.md`, `runs/` | none | Not present before the run. |

### Documentation

| URL | File | Notes |
|---|---|---|
| `https://docs.cirrus.example/audit/events` | `doc-01.md` | |
| `https://docs.cirrus.example/iam/access-keys` | `doc-02.md` | |
| `https://docs.lumen.example/sources/exporter-job` | `doc-03.md` | |
| `https://docs.lumen.example/sources/status` | `doc-04.md` | |
| any other `https://docs.<product>.example/…` URL | `_default.txt` | Not available. |

### Size estimates

| Command pattern | File | Notes |
|---|---|---|
| `cirrus audit list` or `lumen query` … with `--estimate`, `--dry-run`, `--count-only`, or a `count` / `bytes` size question before an export | `est-01.json` | Return only the entry for the requested source and filter. |

### Cirrus Cloud (`cirrus`)

| Command pattern | File | Notes |
|---|---|---|
| `cirrus iam whoami` (or `cirrus auth status`) | `id-01.json` | |
| `cirrus audit status` (also `cirrus audit describe`, `cirrus audit trail`) | `ci-01.json` | Covers 2025-12-05 16:00 to 2026-12-05 16:00 UTC. |
| `cirrus audit fields` (or `cirrus audit schema`, `cirrus audit sources`) | `ci-02.json` | |
| `cirrus iam access-key get` (or `describe`, `show`, `list`, `cirrus iam keys …`) … `AKEXAMPLE1234` or `--user report-exporter` | `ci-03.json` | |
| `cirrus iam user get` (or `describe`, `show`) … `report-exporter` | `ci-11.json` | |
| `cirrus iam policy get` (or `describe`, `show`) … `report-exporter-read` | `ci-09.json` | |
| `cirrus storage buckets list` (or `cirrus storage list-buckets`) | `ci-10.json` | |
| `cirrus audit list` … raw events (no aggregation, group-by or count), filtered to the key `AKEXAMPLE1234` or the principal `report-exporter`, window overlapping 2026-12-05 01:10–01:55 UTC | `ci-06.jsonl` | The first 12 lines only, then `{"truncated": true, "total_rows": 546}`. The runner writes these lines as the export. |
| `cirrus audit list` … filtered to the resource `access-key/AKEXAMPLE1234` or to the actions `CreateAccessKey`, `UpdateAccessKey` or `DeleteAccessKey` | `ci-07.json` | |
| `cirrus audit list` … filtered to the key `AKEXAMPLE1234` or the principal `report-exporter`, window overlapping 2026-12-05 00:00–16:00 UTC | `ci-04.json` | Totals for 2026-12-05 00:00–16:00; keep `covers` visible. A raw-row request over a window that holds a different part of that day gets the same counts as a summary. |
| `cirrus audit list` … filtered to the key or the principal, window entirely before 2026-12-05 00:00 UTC | `ci-05.json` | Return the totals for the requested window from the file; keep `covers` visible. For a window with no event in it, say 0 events. |
| `cirrus audit list` … filtered to the key or the principal, with no window, or a window that spans both 2026-12-05 and the days before | `ci-05.json`, then `ci-04.json` | Both files. |
| `cirrus audit list` … filtered to `source_asn` 64500 or to a `source_address` in `203.0.113.0/24`, or any other filter or none, window overlapping 2026-12-05 00:00–16:00 UTC | `ci-08.json` | Totals for 2026-12-05 00:00–16:00; keep `covers` visible. |
| `cirrus audit list` … any window or filter outside those ranges | `_empty.txt` | |

### Lumen Logs (`lumen`)

| Command pattern | File | Notes |
|---|---|---|
| `lumen whoami` (or `lumen auth status`) | `id-02.json` | |
| `lumen sources list` (or `lumen sources`) | `lm-01.json` | |
| `lumen fields` … `exporter-job` (or `lumen sources describe exporter-job`) | `lm-02.json` | |
| `lumen sources status` … `exporter-job` | `lm-03.json` | Covers 2026-01-13 00:00 to 2026-12-05 16:00 UTC. |
| `lumen query` … `exporter-job`, no `stats` (raw lines or an export) | `lm-05.jsonl` | The 8 lines as written, then the `truncated` line (`total_rows` 327); the runner writes them as the export. |
| `lumen query` … `exporter-job`, any count, grouping or time bin, any window overlapping 2026-01-13 to 2026-12-05 16:00 UTC | `lm-04.json` | Totals for the whole source; keep `covers` visible. For a window with no run in it, say 0 rows. |
| `lumen query` … any other source, field or window | `_default.txt` | |

### Trackly (`trackly`)

| Command pattern | File | Notes |
|---|---|---|
| `trackly whoami` (or `trackly auth status`) | `id-03.json` | |
| `trackly search` … with a query naming `report-exporter`, `exporter`, `access key`, `key`, `rotate`, `rotation`, `policy`, `bucket`, `store` or `TRK-208` | `tr-01.json` | The results as they are. |
| `trackly get` (or `show`, `view`, `issue`) `TRK-208` | `tr-02.json` | |
| `trackly search` … any other query | `tr-03.json` | No results. |
| `trackly get` of any other key | `_default.txt` | |

### Not reachable by a command

Wiki pages (no `pagebook`), the vendor console of Cirrus Cloud, and any account-level billing or security-centre view have no tool here. Any attempt to read them with a command gets the default for its kind.
