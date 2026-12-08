"""Size budget for every SKILL.md (see CLAUDE.md › Size budget).

A SKILL.md is loaded in full on every use, so growth is paid for on every run.
Raising a cap is a founder decision recorded in CHANGELOG.md.
"""

from pathlib import Path

import pytest

SKILLS = Path(__file__).resolve().parent.parent / "skills"

# Bytes. Set at the v0.22.0 sizes, rounded up to the next KiB.
BUDGET = {
    "change-comms": 46 * 1024,
    "cloud-cost-investigate": 56 * 1024,
    "cost-optimize-plan": 56 * 1024,
    "iac-change-execution": 80 * 1024,
    "iac-review": 36 * 1024,
    "pre-flight": 63 * 1024,
    "runtime-trace": 65 * 1024,
    "security-investigate": 38 * 1024,
    "service-discovery": 78 * 1024,
    "service-takeover": 45 * 1024,
    "sre-investigate": 73 * 1024,
}


def test_every_skill_has_a_budget():
    present = {p.parent.name for p in SKILLS.glob("*/SKILL.md")}
    assert present == set(BUDGET), f"add or remove budget rows: {present ^ set(BUDGET)}"


@pytest.mark.parametrize("skill", sorted(BUDGET))
def test_skill_md_within_budget(skill):
    size = (SKILLS / skill / "SKILL.md").stat().st_size
    assert size <= BUDGET[skill], (
        f"{skill}/SKILL.md is {size} B, budget {BUDGET[skill]} B: "
        "trim the same skill first, or ask the founder to raise the cap"
    )
