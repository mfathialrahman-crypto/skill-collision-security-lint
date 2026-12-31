"""Contract checks for the instruction-only marketplace package."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "marketplace" / "agent-skill-security-audit"


def _frontmatter(text: str):
    assert text.startswith("---\n")
    _, raw, body = text.split("---", 2)
    return yaml.safe_load(raw), body


def test_marketplace_skill_frontmatter_is_valid_and_versioned():
    text = (PACKAGE / "SKILL.md").read_text(encoding="utf-8")
    metadata, body = _frontmatter(text)
    assert metadata["name"] == "agent-skill-security-audit"
    assert metadata["version"] == "1.0.1"
    assert isinstance(metadata["description"], str) and metadata["description"].strip()
    assert body.startswith("\n\n# Agent Skill Security Audit")


def test_skill_discloses_instruction_only_scope():
    text = (PACKAGE / "SKILL.md").read_text(encoding="utf-8").lower()
    assert "instruction-only review workflow" in text
    assert "does not bundle or invoke an executable scanner" in text
    assert "do not execute scripts" in text


def test_listing_does_not_claim_an_automated_scanner():
    text = (PACKAGE / "LISTING.md").read_text(encoding="utf-8").lower()
    assert "instruction-only workflow" in text
    assert "does not bundle or invoke an automated scanner" in text
    assert "not a standalone python scanner" in text
    assert "not a certification" in text


def test_sample_report_is_explicitly_synthetic():
    text = (PACKAGE / "examples" / "sample-report.md").read_text(encoding="utf-8").lower()
    assert "synthetic example only" in text
    assert "not a real customer review" in text
    assert "no code was executed" in text
    assert "not a security certification" in text


def test_review_rubric_exists_and_requires_evidence():
    text = (PACKAGE / "references" / "review-rubric.md").read_text(encoding="utf-8").lower()
    assert "## required evidence" in text
    assert "file and exact excerpt" in text
    assert "## scope limitations" in text
