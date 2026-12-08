"""Structure checks for the security-investigate skill.

Paths are relative to the skill directory (this file's parent's parent).
"""

from __future__ import annotations

import re
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
SKILL_MD = SKILL / "SKILL.md"

TEMPLATE_HEADINGS = {
    "ledger.md": [
        "## Intake",
        "## Access and reach",
        "## Chain of custody",
        "## Query log",
        "## Impact",
        "## Clusters",
        "## Layer map",
        "## Hypotheses",
        "## Funnel",
        "## Controls at incident time",
        "## Layer classes",
        "## Gaps",
        "## Lesson candidates",
        "## IOCs",
    ],
    "report.md": [
        "## TL;DR",
        "## Timeline",
        "## Impact",
        "## Clusters",
        "## Layer funnel",
        "## Layer classes",
        "## Hypotheses",
        "## Fixes",
        "## Escalation flags",
        "## Gaps",
        "## To confirm, a human would…",
        "## Cost and time",
    ],
    "case.md": [
        "## What happened",
        "## Path",
        "## What decided it",
        "## Dead ends",
        "## Follow-ups",
        "## Behaviour vocabulary",
    ],
    "environment-notes.md": [
        "## Layer map",
        "## Log sources",
        "## Field meanings",
        "## Never touch",
        "## Pitfalls",
    ],
}

CASE_KEYS = [
    "id",
    "date",
    "env",
    "flow",
    "behaviours",
    "layers",
    "path",
    "layer_classes",
    "label",
    "window_utc",
    "iocs_ref",
    "run",
]

DENYLIST = [
    "AWS", "Amazon", "CloudWatch", "CloudTrail", "GuardDuty", "Datadog",
    "Splunk", "Loki", "Grafana", "Elastic", "Cloudflare", "Akamai", "Fastly",
    "PerimeterX", "HUMAN", "Twilio", "Jira", "Confluence", "Kubernetes",
    "kubectl", "GCP", "Azure", "Sentry", "Okta",
]


def _read(path: Path) -> str:
    assert path.exists(), f"missing file: {path}"
    return path.read_text(encoding="utf-8")


def _method_files() -> list[Path]:
    return sorted((SKILL / "method").glob("*.md"))


def test_templates_have_headings():
    for name, headings in TEMPLATE_HEADINGS.items():
        lines = {ln.rstrip() for ln in _read(SKILL / "templates" / name).splitlines()}
        for heading in headings:
            assert heading in lines, f"{name}: missing heading line {heading!r}"


def test_case_front_matter_keys_in_order():
    text = _read(SKILL / "templates" / "case.md")
    m = re.search(r"```yaml\n(.*?)```", text, re.DOTALL)
    assert m, "case.md: no fenced yaml block"
    keys = re.findall(r"^([a-z_]+):", m.group(1), re.MULTILINE)
    assert keys == CASE_KEYS, f"case.md: front matter keys {keys} != {CASE_KEYS}"


def test_config_defaults():
    text = _read(SKILL / "templates" / "config.md")
    m = re.search(r"```yaml\n(.*?)```", text, re.DOTALL)
    assert m, "config.md: no fenced yaml block"
    block = m.group(1)
    assert re.search(r"^timezone:", block, re.MULTILINE), "config.md: missing timezone:"
    for needle in (r"export_mb: 200\b", r"run_mb: 1024\b", r"day_mb: 2048\b"):
        assert re.search(needle, block), f"config.md: missing {needle}"
    sev = re.search(r"^severity:\n((?:[ \t]+.*\n?)+)", block, re.MULTILINE)
    assert sev, "config.md: no severity section"
    for level in ("SEV1", "SEV2", "SEV3", "SEV4"):
        assert re.search(rf"^[ \t]+{level}:", sev.group(1), re.MULTILINE), f"config.md: missing {level}"


def test_lesson_line_format():
    text = _read(SKILL / "templates" / "lesson.md")
    assert "evidence: <run>/<query ID> · status: candidate|confirmed" in text


def test_skill_frontmatter():
    text = _read(SKILL_MD)
    assert text.startswith("---\n"), "SKILL.md must start with ---"
    end = text.find("\n---", 4)
    assert end != -1, "SKILL.md front matter is not closed"
    fm = text[4:end]
    assert re.search(r"^name: security-investigate\s*$", fm, re.MULTILINE)
    m = re.search(r"^description:\s*(.+?)(?=^\S|\Z)", fm, re.MULTILINE | re.DOTALL)
    assert m, "SKILL.md: no description"
    desc = " ".join(m.group(1).split()).strip("\"'")
    assert len(desc) <= 1024, f"description is {len(desc)} chars"
    assert desc.startswith("Use when"), "description must start with 'Use when'"


def test_skill_length():
    assert len(_read(SKILL_MD).splitlines()) <= 400


def test_relative_links_resolve():
    files = [SKILL_MD, *_method_files(), *sorted((SKILL / "templates").glob("*.md"))]
    assert SKILL_MD.exists(), "SKILL.md is missing"
    for f in files:
        for target in re.findall(r"\]\(([^)\s]+)\)", f.read_text(encoding="utf-8")):
            if target.startswith("#") or re.match(r"https?:", target):
                continue
            path = target.split("#", 1)[0]
            if not path:
                continue
            assert (f.parent / path).exists(), f"{f.name}: broken link {target}"


def test_tool_agnostic():
    assert SKILL_MD.exists(), "SKILL.md is missing"
    for f in [SKILL_MD, *_method_files()]:
        text = f.read_text(encoding="utf-8")
        for word in DENYLIST:
            assert not re.search(rf"\b{re.escape(word)}\b", text), f"{f.name}: contains {word!r}"


METHOD_ANCHORS = {
    "execution.md": ["read-verb-classification", "operator-steps"],
    "evidence.md": ["field-meanings", "export-hygiene", "redaction"],
    "path.md": ["hypothesis-families", "funnel-join", "layer-classes"],
}


def test_method_anchors():
    for name, anchors in METHOD_ANCHORS.items():
        text = _read(SKILL / "method" / name)
        slugs = {
            m.group(1).strip().lower().replace(" ", "-")
            for m in re.finditer(r"^## (.+)$", text, re.MULTILINE)
        }
        for anchor in anchors:
            assert anchor in slugs, f"{name}: missing '## ' heading for anchor #{anchor}"
