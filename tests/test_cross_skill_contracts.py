"""Contracts between skills: a token one skill writes and another names must
exist on both sides, and a skill named as the receiver of a handoff must name
the sender. Add a row whenever a skill starts reading another skill's output."""

from pathlib import Path

import pytest

SKILLS = Path(__file__).resolve().parent.parent / "skills"


def text(rel: str) -> str:
    return (SKILLS / rel).read_text(encoding="utf-8")


def skill_text(skill: str) -> str:
    return "\n".join(p.read_text(encoding="utf-8") for p in sorted((SKILLS / skill).rglob("*.md")))


# (token, producer file, consumer files)
FIELD_CONTRACTS = [
    ("Cataloging date", "service-discovery/SKILL.md", ["pre-flight/SKILL.md"]),
    ("service-discovery/<service>[-<instance>].md", "service-discovery/SKILL.md",
     ["pre-flight/SKILL.md", "pre-flight/assessors/iac-change.md", "cloud-cost-investigate/SKILL.md",
      "cost-optimize-plan/SKILL.md", "iac-change-execution/SKILL.md", "sre-investigate/SKILL.md"]),
    ("## Remediation list (prioritized)", "cloud-cost-investigate/SKILL.md", ["cost-optimize-plan/SKILL.md"]),
    ("**Cloud:**", "cloud-cost-investigate/SKILL.md", ["cost-optimize-plan/SKILL.md"]),
    ("**Scope:**", "cloud-cost-investigate/SKILL.md", ["cost-optimize-plan/SKILL.md"]),
    ("**Date:**", "cloud-cost-investigate/SKILL.md", ["cost-optimize-plan/SKILL.md"]),
    ("runtime-profile-schema", "runtime-trace/SKILL.md", ["service-takeover/SKILL.md"]),
    ("Wiring (configured callers)", "runtime-trace/SKILL.md", ["iac-change-execution/snapshot.md"]),
    ("Notable change events", "runtime-trace/SKILL.md", ["service-takeover/templates/readiness-scorecard-baseline.md"]),
    ("Principals touching this service", "runtime-trace/SKILL.md", ["service-takeover/templates/readiness-scorecard-baseline.md"]),
    ("**IaC change execution for:**", "iac-change-execution/SKILL.md", ["change-comms/SKILL.md"]),
    ("**Execution path:**", "iac-change-execution/SKILL.md", ["change-comms/SKILL.md"]),
    ("**Applied:**", "iac-change-execution/SKILL.md", ["change-comms/SKILL.md"]),
    ("regressed", "iac-change-execution/snapshot.md", ["change-comms/examples/messages.md"]),
    ("**Pre-flight record:**", "iac-change-execution/SKILL.md", ["change-comms/SKILL.md"]),
    ("**Change review (", "iac-change-execution/review.md", ["change-comms/SKILL.md"]),
    ("**Pre-flight assessment for:**", "pre-flight/SKILL.md", ["change-comms/SKILL.md"]),
    ("**Action:**", "pre-flight/SKILL.md", ["change-comms/SKILL.md"]),
    ("Incident=", "iac-change-execution/lanes.md", ["pre-flight/SKILL.md"]),
    ("(plan <plan target>)", "pre-flight/SKILL.md", ["iac-change-execution/SKILL.md"]),
    ("github_repos", "sre-investigate/environment.template.md", ["iac-review/method/reads.md"]),
    ("local_clones", "sre-investigate/environment.template.md", ["iac-review/method/reads.md"]),
    ("catalog:<path:line>", "pre-flight/SKILL.md", []),
    ("datasources", "sre-investigate/environment.template.md", ["security-investigate/SKILL.md"]),
    ("timezone", "sre-investigate/environment.template.md", ["security-investigate/SKILL.md", "change-comms/SKILL.md"]),
    ("## Log sources", "security-investigate/templates/environment-notes.md", ["sre-investigate/SKILL.md"]),
    ("## Field meanings", "security-investigate/templates/environment-notes.md", ["sre-investigate/SKILL.md"]),
    ("## Never touch", "security-investigate/templates/environment-notes.md", ["sre-investigate/SKILL.md"]),
    ("external.md#tickets-and-wiki", "sre-investigate/SKILL.md", ["iac-change-execution/SKILL.md"]),
    ("## Tickets and wiki", "sre-investigate/playbooks/external.md", []),
    ("../access/culibox.md", "sre-investigate/playbooks/external.md", []),
    ("## Mode", "../shared/culibox.md", []),
    ("## Bindings", "sre-investigate/access/culibox.md", []),
    ("${AGENTBOX_BROKER:+x}", "../shared/culibox.md", ["sre-investigate/access/standalone.md"]),
    ("## Refusals", "../shared/culibox.md", ["sre-investigate/access/culibox.md"]),
    ("tickets: agentbox-env <entry>", "sre-investigate/access/culibox.md", ["sre-investigate/environment.template.md"]),
]

# Skills that make cloud, cluster or token calls read the shared Culibox file (#38)
CULIBOX_WIRED = [
    "cloud-cost-investigate", "cost-optimize-plan", "iac-change-execution", "iac-review", "pre-flight",
    "runtime-trace", "security-investigate", "service-discovery", "service-takeover", "sre-investigate",
]

# (token, why it must not appear anywhere under skills/)
FORBIDDEN = [
    ("service-discovery/<service>.md", "the catalog file is <service>[-<instance>].md"),
    ("service-discovery-schema", "service-discovery writes no schema field"),
    ("`Generated` date", "the catalog's stamp is `Cataloging date`"),
    ("code:<catalog path:line>", "the catalog label is catalog:<path:line>"),
]

# (sender, receiver): the receiver's files must name the sender
HANDOFFS = [
    ("cost-optimize-plan", "iac-change-execution"),
    ("sre-investigate", "iac-change-execution"),
    ("sre-investigate", "pre-flight"),
    ("cloud-cost-investigate", "cost-optimize-plan"),
    ("iac-change-execution", "change-comms"),
    ("pre-flight", "change-comms"),
    ("service-discovery", "service-takeover"),
    ("runtime-trace", "service-takeover"),
    ("sre-investigate", "security-investigate"),
    ("security-investigate", "sre-investigate"),
]


@pytest.mark.parametrize("token,producer,consumers", FIELD_CONTRACTS, ids=[c[0] for c in FIELD_CONTRACTS])
def test_field_contract(token, producer, consumers):
    assert token in text(producer), f"{producer} no longer writes {token!r}"
    for consumer in consumers:
        assert token in text(consumer), f"{consumer} no longer names {token!r} (written by {producer})"


@pytest.mark.parametrize("token,why", FORBIDDEN, ids=[f[0] for f in FORBIDDEN])
def test_forbidden_token(token, why):
    hits = [str(p.relative_to(SKILLS)) for p in sorted(SKILLS.rglob("*.md")) if token in p.read_text(encoding="utf-8")]
    assert not hits, f"{token!r} in {hits}: {why}"


@pytest.mark.parametrize("sender,receiver", HANDOFFS, ids=[f"{s}->{r}" for s, r in HANDOFFS])
def test_handoff_is_named_by_receiver(sender, receiver):
    assert sender in skill_text(receiver), f"{receiver} never names {sender}, which hands work to it"


@pytest.mark.parametrize("skill", CULIBOX_WIRED)
def test_culibox_pointer(skill):
    assert (SKILLS.parent / "shared" / "culibox.md").is_file(), "shared/culibox.md is missing"
    assert "../../shared/culibox.md" in (SKILLS / skill / "SKILL.md").read_text(encoding="utf-8"), (
        f"{skill}/SKILL.md does not link ../../shared/culibox.md")
