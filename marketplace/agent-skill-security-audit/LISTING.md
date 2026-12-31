# Agensi listing draft

## Title
Agent Skill Security Audit

## Summary
An instruction-only workflow for a careful, agent-assisted static review of AI agent skill packages. It guides inspection of risky instructions, visible credential exposure, unsafe command patterns, frontmatter issues, and overlapping skill triggers—with evidence and prioritized fixes. It does not bundle or invoke an automated scanner or sandbox.

## Description
AI agent skills can contain unsafe instructions, exposed credentials, risky shell commands, or descriptions that overlap with other skills. This instruction-only package guides an agent through an evidence-based review of the files you provide and turns observations into a clear remediation plan. It does not include a scanner executable, sandbox, or automatic detection engine; findings depend on the reviewing agent's inspection and the evidence supplied.

### What it does
- Reviews SKILL.md frontmatter, naming, descriptions, and referenced files.
- Flags visible secret-like values, risky commands, prompt-injection attempts, network/data-exfiltration behavior, and unsafe execution patterns.
- Compares multiple skill descriptions for likely activation overlap and produces a severity-ranked report with evidence and concrete fixes.

### How to use
Provide one skill folder or a set of skill files. Ask the agent to run the Agent Skill Security Audit. For a multi-skill collision review, provide all descriptions or SKILL.md files to compare.

### Intended use cases
- Pre-publication review of an agent skill.
- Internal quality checks for a team skill library.
- Review of prompt-injection and permission boundaries.
- Comparing skill descriptions before adding them to an agent environment.

### Sample output
See the [synthetic sample audit report](./examples/sample-report.md). It demonstrates evidence, severity, confidence, limitations, and a NOT READY verdict without using real secrets or executing code.

### Requirements
The reviewing agent must be able to read the files you provide. This skill does not require API keys or network access. It is a prompt/workflow package, not a standalone Python scanner or command-line application.

### Limitations
- Static inspection only; it does not execute code or perform sandboxed malware analysis.
- It cannot prove runtime safety or guarantee detection of every secret or attack path.
- Findings are evidence-based indicators, not automatic proof of exploitability.

## FAQ
**Does it run scripts?** No. It reviews supplied file contents and does not execute code.

**Does it send my files to an external service?** The skill instructions do not request network access. Your agent's own file-handling and privacy behavior still depends on the agent platform.

**Does a clean report certify the skill as safe?** No. It is a static review aid, not a certification.

**Can it compare several skills?** Yes, when you provide multiple SKILL.md files or descriptions.

**Does it modify files automatically?** No. It proposes changes; editing requires your authorization.

## Suggested price
$5.99 one-time. This is a launch hypothesis for a focused utility, not a validated market price or sales forecast.
