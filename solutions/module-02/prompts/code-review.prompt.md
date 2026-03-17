---
description: 'Analyze codebase for DRY violations with severity-ranked findings'
agent: ask
tools: ['search', 'read']
---

# DRY Violation Analysis

Scan all Python files in this project and identify Don't Repeat Yourself (DRY) violations.

## Categories

Classify each finding by severity:

- **Critical**: Identical or near-identical logic blocks (>5 lines) appearing in multiple places. These should be extracted into shared functions immediately.
- **Moderate**: Similar patterns that could be abstracted (e.g., repeated query structures, similar validation blocks). These benefit from a shared utility.
- **Minor**: Repeated magic values, strings, or configuration constants. These should be extracted to module-level constants.

## Output Format

For each finding:
1. Severity level
2. Description of the duplication
3. File locations (file:line references)
4. Suggested refactoring with brief before/after code example

End with a summary count: X critical, Y moderate, Z minor.
