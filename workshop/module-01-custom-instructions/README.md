# Module 1 — "The Copilot Customization Stack"
## Custom Instructions  ·  45 min  ·  IDE

---

## Learning Objectives

By the end of this module you will:

- Understand the **Copilot Customization Taxonomy** — the seven config types, when to use each, and how they combine.
- Write a production-grade `copilot-instructions.md` that describes your **project facts** (not a persona).
- Create a file-scoped `.instructions.md` that applies Python-specific rules only to `*.py` files.
- Verify loaded instructions through the generated code output.

---

## 📚 Teachable Moment — The Customization Taxonomy

Before we write any config, let's build a mental model. GitHub Copilot supports seven customization types. Each has a **different purpose, trigger, and scope**. Using the wrong type for a job leads to noisy context, ignored rules, or wasted tokens.

| Type | Purpose | When Applied | Key Insight |
|------|---------|-------------|-------------|
| `copilot-instructions.md` | Project facts: stack, packages, conventions | Every request (always-on) | Factual context — **not** a persona |
| `*.instructions.md` | Targeted rules for specific file types or areas | When files match `applyTo` glob | Different rules for frontend vs. backend |
| Prompt files (`.prompt.md`) | Reusable task templates as `/slash-commands` | On-demand, user-invoked | The "macros" of Copilot |
| Skills (`SKILL.md`) | Multi-step capabilities with scripts and resources | Auto-matched by description | Domain toolkit — open standard |
| Agents (`.agent.md`) | Specialized personas with tool restrictions | When selected or delegated to | Controls tools, model, behavior |
| Hooks | Shell commands at agent lifecycle points | Deterministic, at lifecycle events | Guaranteed execution — not AI-driven |
| MCP Servers | Connect AI to external tools/APIs/databases | When task matches tool description | Universal adapter |

> **Source:** [VS Code Customization Concepts](https://code.visualstudio.com/docs/copilot/concepts/customization)

### The Most Common Mistake

Many tutorials give `copilot-instructions.md` a "role" and "persona":

```markdown
<!-- ❌ WRONG — this is not what copilot-instructions.md is for -->
You are a senior software engineer specializing in Python...
Your mission is to help developers write clear, secure code...
```

`copilot-instructions.md` is **always-on context** — it's included in every single request. It should contain **project facts** that help Copilot understand your codebase:

```markdown
<!-- ✅ RIGHT — factual project context -->
This is a Flask 3.x web application with SQLite persistence via the `sqlite3` stdlib.
We use `pytest` for testing and `ruff` for formatting/linting.
Follow PEP 8. Use type hints for all function signatures.
Prefer f-strings over `.format()`.
```

Personas and roles belong in **custom agents** (Module 4). Task-specific instructions belong in **prompt files** (Module 2) or **skills** (Module 3).

> **📖 Read more:** [Use custom instructions in VS Code](https://code.visualstudio.com/docs/copilot/customization/custom-instructions)

---

## Exercise 1 — Generate Repository-Wide Instructions

### Goal
Use Copilot to analyze your workspace and generate a `copilot-instructions.md` file that describes the project accurately.

### Steps

1. **Open Copilot Chat** (`Ctrl+Shift+I` / `Cmd+Shift+I`).

2. **Type `/init`** in the chat input and press Enter.

   Copilot will scan your workspace — reading `app.py`, `requirements.txt`, the templates, the test file — and generate a `.github/copilot-instructions.md` tailored to what it finds.

3. **Review the generated file.** Open `.github/copilot-instructions.md` and evaluate:
   - Does it mention Flask, SQLite, pytest, and the project structure?
   - Does it specify coding conventions (PEP 8, type hints)?
   - Is it free of persona/role language?

4. **Refine with follow-up prompts.** In the same chat session, ask:
   - *"Add a section about our database conventions — we use raw SQL via sqlite3, parameterized queries only, snake_case for all column and table names."*
   - *"Add that we keep our Flask routes thin — validation and response formatting only. Business logic belongs in separate functions."*

5. **Save** the final version.

### Quality Check

Your `copilot-instructions.md` should include:
- [ ] Technology stack (Flask, SQLite, Jinja2, pytest)
- [ ] Coding standards (PEP 8, type hints, f-strings)
- [ ] Project structure description
- [ ] Database conventions (parameterized SQL, snake_case)
- [ ] Architecture principle (thin routes)
- [ ] **No** persona, role, or mission statement

---

## Exercise 2 — Create File-Scoped Python Instructions

### Goal
Create a `.instructions.md` file that applies Python-specific coding rules only when Copilot is working with `*.py` files.

### Steps

1. **Type `/create-instruction`** in Copilot Chat.

2. **Describe what you want in natural language:**

   > "Create Python coding standards that enforce PEP 8, require type hints for all function signatures, mandate docstrings for public functions, use f-strings over .format(), and always use `with` statements for resource management like database connections and file handles."

3. **Review the generated file.** Copilot will create a file in `.github/instructions/` with YAML frontmatter including `applyTo: "**/*.py"`. Verify:
   - The `applyTo` glob is correct
   - The instructions are specific and actionable (not vague "write clean code")
   - Each rule includes a rationale ("because..." clause)

4. **Test that instructions are applied.** Open `app.py` and ask Copilot: *"Add a DELETE endpoint for products."* Examine the generated code:
   - Does it have type hints on the function signature?
   - Does it include a docstring?
   - Does it use f-strings?
   - Does it use `try/finally` for the database connection?
   - Does it use parameterized SQL with `?` placeholders?

   If the answer is yes — your instructions are working. The generated code should reflect the rules you wrote. If something is missing, refine your instructions and try again.

> **📖 Read more:** [Instructions file format](https://code.visualstudio.com/docs/copilot/customization/custom-instructions#_instructions-file-format)

---

## 📚 Deep Dive — Understanding Instruction Priority

When multiple instruction sources exist, they all get included in the context. Conflicts are resolved by priority:

1. **Personal instructions** (user-level, highest priority)
2. **Repository instructions** (`.github/copilot-instructions.md`)
3. **Organization instructions** (lowest priority)

File-based `.instructions.md` files are additive — they layer on top based on which files the agent is working with.

### Tips for Effective Instructions

- **Include the reasoning behind rules.** When instructions explain *why* a convention exists, the AI makes better decisions in edge cases. Example: *"Use `date-fns` instead of `moment.js` because moment.js is deprecated and increases bundle size."*
- **Show code examples.** The AI responds more effectively to concrete patterns than abstract rules.
- **Skip obvious rules.** Don't tell Copilot to "use proper indentation" — linters handle that.
- **Keep it concise.** Instructions are included in every request. Long instructions consume context window budget.

### Community Examples

Browse community-contributed instructions at [github/awesome-copilot/instructions](https://github.com/github/awesome-copilot/tree/main/instructions) for patterns you can adapt.

> **📖 Read more:** [Tips for writing effective instructions](https://code.visualstudio.com/docs/copilot/customization/custom-instructions#_tips-for-writing-effective-instructions)

---

## Checkpoint

Before moving to Module 2, confirm:

- [ ] `.github/copilot-instructions.md` exists with project facts (no persona)
- [ ] `.github/instructions/` contains a Python-specific `.instructions.md` with `applyTo: "**/*.py"`
- [ ] Both influence Copilot's output — generated code follows your stated conventions
- [ ] Asking Copilot to generate a Flask route produces output that follows your stated conventions
