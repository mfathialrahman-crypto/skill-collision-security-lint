# Review rubric

This rubric supports the Agent Skill Security Audit workflow. It is intentionally conservative.

## Severity

- **Critical:** A live credential is exposed in the supplied material, or a clearly destructive/exfiltrating action is instructed with no meaningful guardrail.
- **High:** A direct path to sensitive-data exposure, unauthorized external action, unsafe code execution, or authority override is evidenced.
- **Medium:** A material risk exists but depends on configuration, user action, or runtime conditions.
- **Low:** Hardening or clarity improvement with limited immediate impact.
- **Informational:** Documentation, maintainability, or activation-quality observation.

## Confidence

- **High:** Directly visible behavior or exact matching content.
- **Medium:** Strong indication, but context is incomplete.
- **Low:** Ambiguous pattern that needs more context.

## Required evidence

Each finding must identify the file and exact excerpt. Line numbers should be included only when they can be established from the supplied content.

## Scope limitations

This is static inspection of supplied text and files. It does not execute scripts, inspect runtime behavior, resolve remote dependencies, verify remote URLs, or guarantee that all secrets and attack paths are detected. A clean report is not a certification or security guarantee.
