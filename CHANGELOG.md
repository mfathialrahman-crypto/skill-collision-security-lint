# Changelog

## 0.1.3 — 2026-12-31

- Validate that YAML frontmatter has complete delimiter lines.
- Report malformed YAML and non-mapping frontmatter instead of treating it as empty metadata.
- Continue security-pattern scanning when frontmatter is invalid.
- Include the description field in dangerous-pattern scanning.
- Add regression tests for malformed, scalar, sequence, empty, unterminated, and inline-delimiter cases.
- Align package metadata and component version identifiers.

## 0.1.2

- Expanded static security patterns for credential-like values, prompt-injection overrides, outbound HTTP writes, known exfiltration hosts, and unsafe command patterns.
- Added per-call YAML loader checks.
