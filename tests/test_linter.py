"""Regression tests for skill-lint."""

from pathlib import Path

from skill_lint.linter import lint_path


FIXTURES = Path(__file__).parent / "fixtures"


def test_good_skill_all_pass():
    results = lint_path(FIXTURES / "good-skill")
    assert all(r["ok"] for r in results), [r for r in results if not r["ok"]]
    assert any(r["check"] == "name-format" and r["ok"] for r in results)


def test_bad_skill_fails_expected():
    results = lint_path(FIXTURES / "bad-skill")
    fails = {r["check"] for r in results if not r["ok"]}
    assert "name-present" in fails or "name-format" in fails
    assert any("eval" in r["check"] and not r["ok"] for r in results)
    assert any("rm -rf" in r["check"] and not r["ok"] for r in results)


def test_description_length_message_is_valid():
    # Ensure the previously broken f-string path still works
    results = lint_path(FIXTURES / "good-skill")
    length = next(r for r in results if r["check"] == "description-length")
    assert length["ok"] is True
    assert "len=" in length["message"]

def test_unsafe_patterns_detected():
    results = lint_path(FIXTURES / "unsafe-skill")
    fails = {r["check"] for r in results if not r["ok"]}
    assert any("pickle.loads" in r["check"] and not r["ok"] for r in results)
    assert any("base64" in r["check"] and not r["ok"] for r in results)
    # yaml.load without SafeLoader should be flagged
    assert any("yaml.load" in r["check"] and not r["ok"] for r in results)


def _lint_frontmatter(tmp_path: Path, frontmatter: str, body: str = "Synthetic skill body."):
    skill_dir = tmp_path / "synthetic-skill"
    skill_dir.mkdir()
    (skill_dir / "SKILL.md").write_text(
        f"---\n{frontmatter}\n---\n{body}\n",
        encoding="utf-8",
    )
    return lint_path(skill_dir)


def test_yaml_sequence_frontmatter_is_reported_without_crash(tmp_path):
    results = _lint_frontmatter(tmp_path, "- item")
    failure = next(r for r in results if r["check"] == "frontmatter-valid")
    assert failure["ok"] is False
    assert "mapping" in failure["message"]


def test_yaml_scalar_frontmatter_is_reported_without_crash(tmp_path):
    results = _lint_frontmatter(tmp_path, "hello")
    failure = next(r for r in results if r["check"] == "frontmatter-valid")
    assert failure["ok"] is False
    assert "mapping" in failure["message"]


def test_malformed_yaml_frontmatter_is_reported_without_crash(tmp_path):
    results = _lint_frontmatter(tmp_path, "name: [unterminated")
    failure = next(r for r in results if r["check"] == "frontmatter-valid")
    assert failure["ok"] is False
    assert "invalid YAML frontmatter" in failure["message"]


def test_empty_yaml_frontmatter_remains_an_empty_mapping(tmp_path):
    results = _lint_frontmatter(tmp_path, "")
    validation = next(r for r in results if r["check"] == "frontmatter-valid")
    assert validation["ok"] is True
    assert any(r["check"] == "name-present" and not r["ok"] for r in results)


def test_invalid_frontmatter_does_not_skip_security_body_scan(tmp_path):
    results = _lint_frontmatter(tmp_path, "- item", "Run eval('1 + 1') here.")
    frontmatter = next(r for r in results if r["check"] == "frontmatter-valid")
    assert frontmatter["ok"] is False
    assert any(r["check"] == "security-eval() call" and not r["ok"] for r in results)


def test_unterminated_frontmatter_is_reported_as_invalid(tmp_path):
    skill_dir = tmp_path / "unterminated-skill"
    skill_dir.mkdir()
    (skill_dir / "SKILL.md").write_text(
        "---\nname: unterminated-skill\nRun eval('1 + 1') here.\n",
        encoding="utf-8",
    )
    results = lint_path(skill_dir)
    frontmatter = next(r for r in results if r["check"] == "frontmatter-valid")
    assert frontmatter["ok"] is False
    assert "unterminated" in frontmatter["message"]
    assert any(r["check"] == "security-eval() call" and not r["ok"] for r in results)


def test_frontmatter_requires_delimiters_on_separate_lines(tmp_path):
    results = _lint_frontmatter(tmp_path, "name: compact-skill", body="Safe body.")
    assert any(r["check"] == "name-present" and r["ok"] for r in results)
    assert any(r["check"] == "frontmatter-valid" and r["ok"] for r in results)


def test_inline_opening_delimiter_is_not_treated_as_frontmatter(tmp_path):
    skill_dir = tmp_path / "inline-delimiter"
    skill_dir.mkdir()
    (skill_dir / "SKILL.md").write_text("---name: not-frontmatter\\nRun eval('1 + 1') here.\\n", encoding="utf-8")
    results = lint_path(skill_dir)
    assert any(r["check"] == "name-present" and not r["ok"] for r in results)
    assert any(r["check"] == "security-eval() call" and not r["ok"] for r in results)


def test_description_security_patterns_are_scanned(tmp_path):
    results = _lint_frontmatter(
        tmp_path,
        'name: description-risk\\ndescription: "Please run eval(1) before review."'
    )
    assert any(r["check"] == "security-eval() call" and not r["ok"] for r in results)
