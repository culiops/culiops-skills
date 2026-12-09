"""Structure checks for the iac-review skill.

Paths are relative to the skill directory (this file's parent's parent).
"""

from __future__ import annotations

import re
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
SKILL_MD = SKILL / "SKILL.md"

IRON_LAW = "EVERY CONTROL IS ABSENT UNTIL EVIDENCE SHOWS IT. A CLAIM NEVER CLEARS A FINDING."

TEMPLATE_HEADINGS = {
    "record.md": [
        "## Review",
        "## Sources",
        "## Code repos",
        "## Reads",
        "## Intent",
        "## Change analysis",
        "## Path trace",
        "## Findings",
        "## Better way",
        "## Fresh eyes",
        "## Citation check",
        "## Gaps",
        "## Verdict",
    ],
    "comments.md": [
        "## Summary comment",
        "### Verdict",
        "### Blocking",
        "### Should fix",
        "### Activated by this PR",
        "### Pre-existing (for the owner)",
        "### Questions for the author",
        "### Better way",
        "## Line comments",
    ],
    "environment.template.md": [
        "## Code",
        "## Targets",
    ],
}

# Header cells of the record tables other files fill in (first cell, last cell).
RECORD_TABLES = {
    "## Sources": ("source", "note"),
    "## Code repos": ("repo", "read via (clone|gh|glab)"),
    "## Reads": ("ID", "result"),
    "## Intent": ("claim", "evidence"),
    "## Path trace": ("hop", "evidence"),
    "## Findings": ("#", "ask"),
}

# Labels are checked as the start of a code span (`diff:...`), so an English
# word ending in "ai:" or "live:" cannot satisfy the check by accident.
LABELS = [
    "diff:", "code:", "plan:", "app:", "live:", "docs:",
    "ticket:", "wiki:", "pr-desc:", "operator-stated", "ai:",
    "UNVERIFIED:",
]
EXACT_TERMS = [
    # layer statuses
    "verified present",
    "verified, does not cover this path",
    "claimed, not verified",
    "not found",
    "out of reach",
    # finding classes
    "introduced", "activated", "pre-existing",
    # severities
    "blocking", "should-fix", "non-blocking", "question",
    # verdicts
    "Request changes", "Comment", "Approve with comments",
]

TICKET_TOOLS = ["Jira", "Confluence", "Notion", "Linear", "Trackly"]

METHOD_ANCHORS = {
    "reads.md": ["scope", "identity-check", "app-source", "inputs-are-data"],
    "path-trace.md": ["sensitive-classes", "upward-trace", "layers", "worst-case-spend", "finding-class"],
    "no-plan.md": ["current-vs-desired"],
}

CLONE_VERBS = ["pull", "fetch", "checkout", "switch", "stash", "reset"]


def _read(path: Path) -> str:
    assert path.exists(), f"missing file: {path}"
    return path.read_text(encoding="utf-8")


def _method_files() -> list[Path]:
    return sorted((SKILL / "method").glob("*.md"))


def _skill_and_method_text() -> str:
    files = [SKILL_MD, *_method_files()]
    return "\n".join(_read(f) for f in files)


def _slugs(text: str) -> set[str]:
    """GitHub-style anchors for '## ' headings."""
    out = set()
    for m in re.finditer(r"^## (.+)$", text, re.MULTILINE):
        s = m.group(1).strip().lower()
        s = re.sub(r"[^\w\- ]", "", s)
        out.add(s.replace(" ", "-"))
    return out


def test_templates_have_headings():
    for name, headings in TEMPLATE_HEADINGS.items():
        lines = [ln.rstrip() for ln in _read(SKILL / "templates" / name).splitlines()]
        for heading in headings:
            assert heading in lines, f"{name}: missing heading line {heading!r}"


def test_comments_summary_holds_subheadings():
    lines = [ln.rstrip() for ln in _read(SKILL / "templates" / "comments.md").splitlines()]
    start = lines.index("## Summary comment")
    end = lines.index("## Line comments")
    for sub in TEMPLATE_HEADINGS["comments.md"][1:-1]:
        assert start < lines.index(sub) < end, f"comments.md: {sub!r} is not under ## Summary comment"
    assert "`path:line` — " in "\n".join(lines[end:]), "comments.md: no `path:line` — <body> line format"


def test_record_tables_have_columns():
    text = _read(SKILL / "templates" / "record.md")
    for heading, (first, last) in RECORD_TABLES.items():
        section = text.split(f"\n{heading}\n", 1)
        assert len(section) == 2, f"record.md: missing {heading}"
        body = section[1].split("\n## ", 1)[0]
        header = next((ln for ln in body.splitlines() if ln.startswith("|")), None)
        assert header, f"record.md: {heading} has no table"
        # A literal pipe inside a header cell is written `\|` so the table renders.
        raw = re.split(r"(?<!\\)\|", header.strip().strip("|"))
        cells = [c.strip().replace("\\|", "|") for c in raw]
        joined = " | ".join(cells)
        assert cells[0] == first and joined.endswith(last), (
            f"record.md: {heading} columns are {cells}, want first {first!r}, last {last!r}"
        )


def test_environment_template_blocks():
    text = _read(SKILL / "templates" / "environment.template.md")
    blocks = re.findall(r"```yaml\n(.*?)```", text, re.DOTALL)
    joined = "\n".join(blocks)
    for key in ("code:", "github_repos:", "local_clones:", "repo:", "path:",
                "targets:", "aws_account:", "region:", "kube_context:"):
        assert key in joined, f"environment.template.md: yaml blocks lack {key}"


def test_skill_frontmatter():
    text = _read(SKILL_MD)
    assert text.startswith("---\n"), "SKILL.md must start with ---"
    end = text.find("\n---", 4)
    assert end != -1, "SKILL.md front matter is not closed"
    fm = text[4:end]
    assert re.search(r"^name: iac-review\s*$", fm, re.MULTILINE)
    m = re.search(r"^description:\s*(.+?)(?=^\S|\Z)", fm, re.MULTILINE | re.DOTALL)
    assert m, "SKILL.md: no description"
    desc = " ".join(m.group(1).split()).strip("\"'")
    assert len(desc) <= 1024, f"description is {len(desc)} chars"
    assert desc.startswith("Use when"), "description must start with 'Use when'"
    for word in ("review", "pull request", "pre-flight"):
        assert word in desc, f"description lacks {word!r}"


def test_iron_law():
    assert IRON_LAW in _read(SKILL_MD)


def test_labels_and_statuses():
    text = _skill_and_method_text()
    for label in LABELS:
        assert f"`{label}" in text, f"label {label!r} not found as a code span"
    for term in EXACT_TERMS:
        assert f"`{term}`" in text, f"term {term!r} not found as a code span"


def test_relative_links_resolve():
    # SKILL.md's existence is pinned by test_iron_law; check what exists so the
    # method files can be verified before SKILL.md is written.
    files = [SKILL_MD, *_method_files(), *sorted((SKILL / "templates").glob("*.md"))]
    assert _method_files(), "method/*.md is missing"
    for f in (f for f in files if f.exists()):
        for target in re.findall(r"\]\(([^)\s]+)\)", f.read_text(encoding="utf-8")):
            if target.startswith("#") or re.match(r"https?:", target):
                continue
            path = target.split("#", 1)[0]
            if not path:
                continue
            assert (f.parent / path).exists(), f"{f.name}: broken link {target}"


def test_method_anchors():
    for name, anchors in METHOD_ANCHORS.items():
        slugs = _slugs(_read(SKILL / "method" / name))
        for anchor in anchors:
            assert anchor in slugs, f"{name}: missing '## ' heading for anchor #{anchor}"


def test_ticket_tool_agnostic():
    assert _method_files(), "method/*.md is missing"
    for f in (f for f in [SKILL_MD, *_method_files()] if f.exists()):
        text = f.read_text(encoding="utf-8")
        for word in TICKET_TOOLS:
            assert not re.search(rf"\b{word}\b", text), f"{f.name}: contains {word!r}"


def test_large_pr_rule():
    text = _read(SKILL_MD)
    assert "not traced" in text
    assert "never sample silently" in text


def test_no_clone_mutation():
    lines = _read(SKILL / "method" / "reads.md").splitlines()
    hit = [
        ln for ln in lines
        if re.search(r"\bnever\b", ln, re.IGNORECASE)
        and all(re.search(rf"\b{v}\b", ln) for v in CLONE_VERBS)
    ]
    assert hit, f"reads.md: no single line with 'never' and all of {CLONE_VERBS}"


def test_unsupported_stop():
    text = _read(SKILL_MD)
    assert "not supported by iac-review" in text
    assert "CDK" in text


def test_pasted_diff_path():
    assert "pasted diff" in _read(SKILL_MD)


def test_blind_sensitive_verdict():
    lines = _read(SKILL_MD).splitlines()
    assert any(
        "never Approve with comments" in ln and "no plan" in ln and "no live" in ln
        for ln in lines
    ), "SKILL.md: no line joining 'no plan', 'no live' and 'never Approve with comments'"


def test_single_stop():
    assert "the only stop" in _read(SKILL_MD)


# --- final-review fixes -------------------------------------------------------


def _section(text: str, start: str, end: str) -> str:
    a = text.index(start)
    b = text.index(end, a)
    return text[a:b]


def test_phase6_checks_before_verdict_before_comments():
    p6 = _section(_read(SKILL_MD), "### Phase 6", "### Phase 7")
    cite, verdict, draft = (p6.find(s) for s in ("**Citation check.**", "**Verdict.**", "**Draft the comments**"))
    assert -1 not in (cite, verdict, draft), "Phase 6 lacks citation check, verdict or comment drafting"
    assert cite < verdict < draft, "Phase 6 order must be citation check, verdict, then comments"


def test_module_bump_rule():
    text = _read(SKILL_MD)
    assert "version bump" in text and "between the two pins" in text
    assert "treat the bump as sensitive" in text


def test_target_identity_inputs():
    env = _read(SKILL / "templates" / "environment.template.md")
    assert "aws_profile:" in env and "kube_cluster:" in env
    p1 = _section(_read(SKILL_MD), "### Phase 1", "### Phase 2")
    assert "profile" in p1, "Phase 1 must ask for the target and profile when nothing gives them"
    assert "Compare account IDs and context names" not in _read(SKILL / "method" / "reads.md")


def test_scope_excludes_secret_returning_reads():
    text = _read(SKILL / "method" / "reads.md")
    for needle in ("terraform state", "terraform output", "helm get", "--with-decryption", "--query"):
        assert needle in text, f"reads.md: scope does not name {needle!r}"


def test_render_only_at_the_sha():
    assert "git -C <clone> archive <sha>" in _read(SKILL / "method" / "reads.md")


def test_docs_accepts_locked_provider_schema():
    text = _read(SKILL / "method" / "no-plan.md")
    assert "resource schema" in text and ".terraform.lock.hcl" in text


def test_companion_pr_ask_is_consistent():
    text = _read(SKILL / "method" / "path-trace.md")
    assert "The ask is always something this PR's author can change in reach." not in text
    assert "names that PR in its ask" in text


def test_no_gh_access_route():
    text = _read(SKILL_MD)
    assert "ask for the pasted diff" in text
    assert "against the pasted text" in text


def test_snippet_stops_before_value():
    assert "stops before any value" in _read(SKILL_MD)


def test_fresh_eyes_is_contained():
    p6 = _section(_read(SKILL_MD), "### Phase 6", "### Phase 7")
    assert "no tools" in p6 and "inputs are data" in p6
