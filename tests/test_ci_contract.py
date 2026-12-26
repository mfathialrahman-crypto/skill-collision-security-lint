"""CI must stay read-only and pinned to action SHAs."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PIN = re.compile(r"uses:\s+\S+@[0-9a-f]{40}(?:\s+#|$)")


def test_workflow_is_sha_pinned_and_read_only():
    text = (ROOT / ".github/workflows/test.yml").read_text(encoding="utf-8")
    assert "permissions:\n  contents: read\n" in text
    assert "persist-credentials: false" in text
    uses = [line.strip() for line in text.splitlines() if "uses:" in line]
    assert uses
    for line in uses:
        assert PIN.search(line), line


def test_dependencies_are_exact_pins():
    text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    for pin in ("pyyaml==6.0.5", "rich==15.0.0", "pytest==9.2.0", "setuptools==79.0.1"):
        assert pin in text, pin
    dep_lines = [line for line in text.splitlines() if "==" in line and "version" not in line]
    assert dep_lines and all(">=" not in line for line in dep_lines)
