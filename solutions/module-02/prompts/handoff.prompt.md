---
description: 'Generate a structured handoff document summarizing the current session for context transfer.'
agent: ask
---

# Context Handoff

Analyze the current chat session and generate a structured handoff document. Include:

## 1. What Was Accomplished
List all changes made, with specific file paths and a one-line description of each change.

## 2. What's In-Flight
Describe any partially completed work — what was started but not finished.

## 3. Known Issues
List any problems discovered but not yet fixed, with file references.

## 4. Key Decisions
Document design choices made during this session and the rationale behind each.

## 5. Next Steps
Provide a numbered, actionable list of exactly what to do next. Each step should be specific enough for a new session to pick up immediately.

---

Format as clean markdown. This document will be pasted into a new chat session to transfer context.
