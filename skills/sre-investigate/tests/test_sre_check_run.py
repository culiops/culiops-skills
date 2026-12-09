"""check-run: mechanical check of a finished sre-investigate run directory."""

import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "bin" / "check-run"

LEDGER = """# Ledger: orders-api prod 20261209-0910

Mode: Fast

## Query log

| ID | Start (UTC) | Source | Range | Est. cost | Result |
|---|---|---|---|---|---|
| W1-Q1 | 09:10:02 | aws ecs describe-services | 08:00-09:10 | free | deployment 09:02, rev 41 -> 42 · Confirmed |
| W1-Q2 | 09:10:02 | cloudwatch ALB 5xx | 08:00-09:10, 60s | 3 requests | 0.2% -> 7.1% from 09:04 · Confirmed |
| W2-Q4 (was H1-Q1) | 09:12:40 | cw-logs insights | 09:00-09:10 | 0.1 GB | errors only on rev 42 · Confirmed |

## Gaps
"""

FAST_REPORT = """# Investigation: orders-api prod: 5xx after deploy

Run: orders-api-prod-20261209-0910 · Mode: Fast · Window: 09:04-09:10 UTC

## TL;DR

| Field | Value |
|---|---|
| Cause | Revision 42 fails on the checkout path · label: Likely |

## Impact

7.1% of requests failed from 09:04 UTC (W1-Q2).

## Causal chain

1. Trigger: deployment of revision 42 at 09:02 · Confirmed · W1-Q1
2. Mechanism: errors only on revision 42 tasks · Likely · W2-Q4
3. Symptom: ALB 5xx at 7.1% · Confirmed · W1-Q2

## Gaps

none

## To confirm, a human would…

1. none

## Follow-ups

none

## Cost

3 queries
"""


def run_check(tmp_path, report=FAST_REPORT, ledger=LEDGER):
    run = tmp_path / "run"
    run.mkdir()
    (run / "report.md").write_text(report, encoding="utf-8")
    (run / "ledger.md").write_text(ledger, encoding="utf-8")
    proc = subprocess.run([sys.executable, "-I", str(SCRIPT), str(run)], capture_output=True, text=True)
    return proc.returncode, proc.stdout.strip().splitlines()


def test_valid_fast_report_passes(tmp_path):
    code, out = run_check(tmp_path)
    assert code == 0
    assert out[-1] == "check-run: OK — 4 citations, 3 query rows"


def test_cited_id_missing_from_ledger(tmp_path):
    code, out = run_check(tmp_path, report=FAST_REPORT.replace("(W1-Q2)", "(W1-Q9)"))
    assert code == 1
    assert any(line.startswith("FAIL cited-id-missing report.md:") and "W1-Q9" in line for line in out)
    assert out[-1] == "check-run: FAIL — 1 problems"


def test_reused_citation_is_not_looked_up(tmp_path):
    report = FAST_REPORT.replace("(W1-Q2)", "(reused orders-api-prod-20261208-2200/W1-Q7)")
    code, _ = run_check(tmp_path, report=report)
    assert code == 0


def test_chain_step_without_citation(tmp_path):
    code, out = run_check(tmp_path, report=FAST_REPORT.replace("· Likely · W2-Q4", "· Likely"))
    assert code == 1
    assert any(line.startswith("FAIL chain-step-uncited report.md:") for line in out)


def test_chain_step_cited_by_file_and_line_passes(tmp_path):
    report = FAST_REPORT.replace("· Likely · W2-Q4", "· Likely · orders_api/handlers/checkout.py:88")
    code, _ = run_check(tmp_path, report=report)
    assert code == 0


def test_clock_time_is_not_a_citation(tmp_path):
    code, out = run_check(tmp_path, report=FAST_REPORT.replace("at 09:02 · Confirmed · W1-Q1", "at 09:02 · Confirmed"))
    assert code == 1
    assert any(line.startswith("FAIL chain-step-uncited report.md:") for line in out)


def test_tldr_label_above_weakest_link(tmp_path):
    code, out = run_check(tmp_path, report=FAST_REPORT.replace("label: Likely", "label: Confirmed"))
    assert code == 1
    assert any(line.startswith("FAIL label-above-weakest report.md:") for line in out)


def test_missing_heading(tmp_path):
    code, out = run_check(tmp_path, report=FAST_REPORT.replace("## Gaps\n\nnone\n\n", ""))
    assert code == 1
    assert any(line.startswith("FAIL heading-missing report.md") and "Gaps" in line for line in out)


def test_headings_out_of_order(tmp_path):
    swapped = FAST_REPORT.replace("## Follow-ups\n\nnone\n\n## Cost\n\n3 queries\n", "## Cost\n\n3 queries\n\n## Follow-ups\n\nnone\n")
    code, out = run_check(tmp_path, report=swapped)
    assert code == 1
    assert any(line.startswith("FAIL heading-order report.md") for line in out)


def test_no_cause_fast_report_passes(tmp_path):
    start = FAST_REPORT.index("## Causal chain")
    end = FAST_REPORT.index("## Gaps")
    report = FAST_REPORT[:start] + "## Causal chain\n\nnone\n\n" + FAST_REPORT[end:]
    report = report.replace("Revision 42 fails on the checkout path · label: Likely", "none found · label: Assumed")
    code, _ = run_check(tmp_path, report=report)
    assert code == 0


def test_duplicate_query_id(tmp_path):
    ledger = LEDGER.replace("| W2-Q4 (was H1-Q1) |", "| W1-Q2 (was H1-Q1) |")
    code, out = run_check(tmp_path, ledger=ledger)
    assert code == 1
    assert any(line.startswith("FAIL query-id-duplicate ledger.md:") for line in out)


def test_query_row_with_empty_result(tmp_path):
    ledger = LEDGER.replace("deployment 09:02, rev 41 -> 42 · Confirmed", " ")
    code, out = run_check(tmp_path, ledger=ledger)
    assert code == 1
    assert any(line.startswith("FAIL query-row-incomplete ledger.md:") for line in out)


def test_report_without_mode(tmp_path):
    code, out = run_check(tmp_path, report=FAST_REPORT.replace(" · Mode: Fast", ""))
    assert code == 1
    assert any(line.startswith("FAIL no-mode report.md") for line in out)


def test_missing_run_directory(tmp_path):
    proc = subprocess.run([sys.executable, "-I", str(SCRIPT), str(tmp_path / "absent")], capture_output=True, text=True)
    assert proc.returncode == 2
    assert proc.stdout.strip().startswith("check-run: cannot read ")


DEEP_REPORT = """# Investigation: orders-api prod: 5xx after deploy

Run: orders-api-prod-20261209-0910 · Mode: Deep · Window: 09:04-09:10 UTC

## TL;DR

| Field | Value |
|---|---|
| Cause | Revision 42 fails on the checkout path · label: Likely |

## Impact

7.1% of requests failed from 09:04 UTC (W1-Q2).

## Recurrence

| Source | Window | Occurrences | When (UTC) | Normal vs incident |
|---|---|---|---|---|
| 5xx alarm | 30d | 0 | none | not applicable |

## Timeline

| Time (UTC) | Time (local) | Event | Evidence |
|---|---|---|---|
| 09:02 | 10:02 | revision 42 deployed | W1-Q1 |

## Causal chain

1. Trigger: deployment of revision 42 at 09:02 · Confirmed · W1-Q1
2. Mechanism: errors only on revision 42 tasks · Likely · W2-Q4
3. Symptom: ALB 5xx at 7.1% · Confirmed · W1-Q2

## Evidence

Errors appear only on revision 42 tasks (W2-Q4).

## Ruled out

| Hypothesis | Why | Query |
|---|---|---|
| Load spike | request count flat against the baseline | W1-Q2 |

## Open hypotheses

none

## Gaps

none

## To confirm, a human would…

1. none

## Follow-ups

none

## Cost

3 queries
"""


def test_valid_deep_report_passes(tmp_path):
    code, out = run_check(tmp_path, report=DEEP_REPORT, ledger=LEDGER.replace("Mode: Fast", "Mode: Deep"))
    assert code == 0
    assert out[-1] == "check-run: OK — 7 citations, 3 query rows"


def test_deep_report_missing_a_deep_heading(tmp_path):
    report = DEEP_REPORT.replace("## Evidence\n\nErrors appear only on revision 42 tasks (W2-Q4).\n\n", "")
    code, out = run_check(tmp_path, report=report)
    assert code == 1
    assert any(line.startswith("FAIL heading-missing report.md") and "Evidence" in line for line in out)


def test_ruled_out_row_without_query(tmp_path):
    report = DEEP_REPORT.replace("flat against the baseline | W1-Q2 |", "flat against the baseline | dashboard |")
    code, out = run_check(tmp_path, report=report)
    assert code == 1
    assert any(line.startswith("FAIL ruled-out-uncited report.md:") for line in out)


def test_ruled_out_none_passes(tmp_path):
    start = DEEP_REPORT.index("## Ruled out")
    end = DEEP_REPORT.index("## Open hypotheses")
    report = DEEP_REPORT[:start] + "## Ruled out\n\nnone\n\n" + DEEP_REPORT[end:]
    code, _ = run_check(tmp_path, report=report)
    assert code == 0


def test_heading_not_in_the_mode_list(tmp_path):
    report = FAST_REPORT.replace("## Gaps\n", "## Timeline\n\n09:02 deploy (W1-Q1)\n\n## Gaps\n")
    code, out = run_check(tmp_path, report=report)
    assert code == 1
    assert any(line.startswith("FAIL heading-extra report.md:") and "Timeline" in line for line in out)


def test_chain_without_numbered_steps(tmp_path):
    start = FAST_REPORT.index("## Causal chain")
    end = FAST_REPORT.index("## Gaps")
    report = FAST_REPORT[:start] + "## Causal chain\n\nThe deploy broke checkout.\n\n" + FAST_REPORT[end:]
    code, out = run_check(tmp_path, report=report)
    assert code == 1
    assert any(line.startswith("FAIL chain-step-uncited report.md:") for line in out)


def test_ids_listed_with_a_slash_are_both_looked_up(tmp_path):
    code, out = run_check(tmp_path, report=FAST_REPORT.replace("(W1-Q2)", "(W1-Q2/W1-Q9)"))
    assert code == 1
    assert any(line.startswith("FAIL cited-id-missing report.md:") and "W1-Q9" in line for line in out)


def test_tldr_cause_without_label(tmp_path):
    code, out = run_check(tmp_path, report=FAST_REPORT.replace(" · label: Likely", ""))
    assert code == 1
    assert any(line.startswith("FAIL label-above-weakest report.md:") for line in out)


def test_split_query_log_table_still_counts_every_row(tmp_path):
    ledger = LEDGER.replace("| W2-Q4 (was H1-Q1) |", "\n| W2-Q4 (was H1-Q1) |")
    code, out = run_check(tmp_path, ledger=ledger)
    assert code == 0
    assert out[-1] == "check-run: OK — 4 citations, 3 query rows"


def test_problems_are_all_reported(tmp_path):
    report = FAST_REPORT.replace("(W1-Q2)", "(W1-Q9)").replace("· Likely · W2-Q4", "· Likely")
    code, out = run_check(tmp_path, report=report)
    assert code == 1
    assert out[-1] == "check-run: FAIL — 2 problems"


def test_ledger_without_query_log(tmp_path):
    ledger = LEDGER.replace("## Query log", "## Queries")
    code, out = run_check(tmp_path, ledger=ledger)
    assert code == 1
    assert any(line.startswith("FAIL query-log-missing ledger.md:") for line in out)


def test_query_row_with_unmerged_worker_id(tmp_path):
    ledger = LEDGER.replace("| W2-Q4 (was H1-Q1) |", "| H1-Q1 |")
    code, out = run_check(tmp_path, ledger=ledger, report=FAST_REPORT.replace("· W2-Q4", "· W1-Q1"))
    assert code == 1
    assert any(line.startswith("FAIL query-row-incomplete ledger.md:") and "H1-Q1" in line for line in out)


def test_ruled_out_written_as_prose(tmp_path):
    start = DEEP_REPORT.index("## Ruled out")
    end = DEEP_REPORT.index("## Open hypotheses")
    report = DEEP_REPORT[:start] + "## Ruled out\n\nA load spike: traffic was flat.\n\n" + DEEP_REPORT[end:]
    code, out = run_check(tmp_path, report=report)
    assert code == 1
    assert any(line.startswith("FAIL ruled-out-uncited report.md:") for line in out)


def test_chain_step_label_and_citation_on_indented_continuation_pass(tmp_path):
    report = FAST_REPORT.replace("2. Mechanism: errors only on revision 42 tasks · Likely · W2-Q4",
                                 "2. Mechanism: errors only on revision 42 tasks.\n   - 0 errors on revision 41\n   - Likely · W2-Q4")
    code, out = run_check(tmp_path, report=report)
    assert code == 0
    assert out[-1] == "check-run: OK — 4 citations, 3 query rows"


def test_chain_step_continuation_ends_at_an_unindented_line(tmp_path):
    report = FAST_REPORT.replace("3. Symptom: ALB 5xx at 7.1% · Confirmed · W1-Q2",
                                 "3. Symptom: ALB 5xx at 7.1%\n\nConfirmed · W1-Q2")
    code, out = run_check(tmp_path, report=report)
    assert code == 1
    assert any(line.startswith("FAIL chain-step-uncited report.md:") for line in out)


# Fix pass after the Part C review.

import pytest


def test_uncited_assumed_step_passes(tmp_path):
    report = FAST_REPORT.replace("errors only on revision 42 tasks · Likely · W2-Q4",
                                 "vendor rejects the payload · Assumed · not visible from here (see Gaps)")
    report = report.replace("label: Likely", "label: Assumed")
    code, out = run_check(tmp_path, report=report)
    assert code == 0, out


def test_second_standing_chain_does_not_cap_the_tldr(tmp_path):
    report = FAST_REPORT.replace(
        "3. Symptom: ALB 5xx at 7.1% · Confirmed · W1-Q2\n",
        "3. Symptom: ALB 5xx at 7.1% · Confirmed · W1-Q2\n\nSecond standing explanation:\n\n"
        "1. Trigger: config push at 09:01 · Assumed\n2. Mechanism: pool size halved · Assumed\n")
    code, out = run_check(tmp_path, report=report)
    assert code == 0, out


@pytest.mark.parametrize("written", ["label: `Likely`", "label: **Likely**", "Label: Likely", "**label:** Likely"])
def test_tldr_label_formatting_variants_pass(tmp_path, written):
    code, out = run_check(tmp_path, report=FAST_REPORT.replace("label: Likely", written))
    assert code == 0, out


@pytest.mark.parametrize("body", ["None found.", "none: no hypothesis survived (see Gaps)"])
def test_no_cause_chain_variants_pass(tmp_path, body):
    start = FAST_REPORT.index("## Causal chain")
    end = FAST_REPORT.index("## Gaps")
    report = FAST_REPORT[:start] + f"## Causal chain\n\n{body}\n\n" + FAST_REPORT[end:]
    code, out = run_check(tmp_path, report=report)
    assert code == 0, out


def test_heading_inside_code_fence_is_not_a_heading(tmp_path):
    report = FAST_REPORT.replace("7.1% of requests failed from 09:04 UTC (W1-Q2).\n",
                                 "7.1% of requests failed from 09:04 UTC (W1-Q2).\n\n```\n## not a heading\n```\n")
    code, out = run_check(tmp_path, report=report)
    assert code == 0, out


def test_capitalised_label_word_in_continuation_prose_does_not_cap(tmp_path):
    report = FAST_REPORT.replace(
        "at 09:02 · Confirmed · W1-Q1\n",
        "at 09:02 · Confirmed · W1-Q1\n   - Assumed earlier from the ticket; the event log settles it (W1-Q1)\n")
    code, out = run_check(tmp_path, report=report)
    assert code == 0, out


@pytest.mark.parametrize("mode", ["Mode: Fast → Deep", "Mode: Deep (continued from Fast)"])
def test_go_deep_mode_line_reads_as_deep(tmp_path, mode):
    code, out = run_check(tmp_path, report=DEEP_REPORT.replace("Mode: Deep", mode))
    assert code == 0, out


def test_helper_profile_row_without_wave_id_passes(tmp_path):
    ledger = LEDGER.replace("| W1-Q1 |", "| PB-Q1..Q17 | 09:09:30 | helper profile reads | n/a | free | see raw/profile.md |\n| W1-Q1 |")
    code, out = run_check(tmp_path, ledger=ledger)
    assert code == 0, out
    assert out[-1] == "check-run: OK — 4 citations, 4 query rows"
