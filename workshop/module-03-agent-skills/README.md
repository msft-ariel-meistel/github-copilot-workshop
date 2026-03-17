# Module 3 — "Institutional Knowledge"
## Agent Skills  ·  45 min  ·  IDE

---

## Learning Objectives

By the end of this module you will:

- Understand how **Agent Skills** differ from instructions and prompt files.
- Know the skill loading process (discovery → instructions → resource access).
- Create a skill that encodes your team's development patterns.
- Experience automatic skill matching and explicit `/` invocation.

---

## 📚 Teachable Moment — Skills vs. Instructions vs. Prompt Files

You now have three customization types. Here's when to use each:

| | Instructions | Prompt Files | Agent Skills |
|---|---|---|---|
| **What it is** | Coding standards | Task template | Multi-step capability with resources |
| **Trigger** | Automatic (always-on or glob match) | Manual (`/command`) | Auto-matched by description, or `/command` |
| **Contents** | Rules only | A single prompt | Instructions + scripts + examples + resources |
| **Portability** | VS Code + GitHub.com | VS Code local | **Open standard** — VS Code, CLI, Coding Agent |
| **Best for** | "Always follow PEP 8" | "Scaffold a component" | "Here's how our team builds a complete feature" |

The key differentiator: **Skills are portable.** They follow the [Agent Skills open standard](https://agentskills.io/) and work across VS Code, Copilot CLI, and the Copilot Coding Agent.

### How Skills Load (3 Levels)

Skills use progressive loading to stay context-efficient:

1. **Discovery:** Copilot reads only the `name` and `description` from the YAML frontmatter — enough to decide relevance.
2. **Instructions loading:** If the task matches, Copilot loads the full `SKILL.md` body into context.
3. **Resource access:** Additional files (scripts, templates, examples) in the skill directory are only loaded when the instructions reference them.

This means you can install many skills without consuming context. Only what's relevant loads.

> **📖 Read more:** [Use Agent Skills in VS Code](https://code.visualstudio.com/docs/copilot/customization/agent-skills)

---

## Exercise 1 — Browse Community Skills

### Goal
Build intuition for what good skills look like by studying real examples.

### Steps

1. **Visit** [github/awesome-copilot/skills](https://github.com/github/awesome-copilot/tree/main/skills) in your browser.

2. **Pick 2–3 skills** that look interesting. Read their `SKILL.md` files and note:
   - How is the description written? (Specific enough that Copilot auto-matches correctly)
   - What's the step-by-step structure?
   - Do they include code examples, naming conventions, or checklists?
   - Do they bundle additional files (scripts, templates)?

3. Also browse [anthropics/skills](https://github.com/anthropics/skills) for alternative patterns.

4. **Discuss** with your neighbor: what makes a skill description effective vs. too broad?

> **Key insight:** A skill with the description "helps with coding" will match everything and add noise. A skill with "scaffolds a Flask REST endpoint with SQLite persistence, pytest tests, and seed data following our team's naming conventions" will match precisely when needed.

---

## Exercise 2 — Create a Flask Feature Skill

### Goal
Build a skill that encodes your team's complete workflow for adding a feature to this Flask app.

### Steps

1. **Type `/create-skill`** in Agent Mode chat.

2. **Describe the skill in natural language:**

   > "Create a skill for adding a complete feature to our Flask + SQLite application. The skill should guide Copilot through these steps:
   >
   > 1. Define the SQLite table schema with a CREATE TABLE statement in schema.sql — use snake_case, include id as INTEGER PRIMARY KEY AUTOINCREMENT, include created_at with a default datetime.
   > 2. Add a dataclass model in models.py with a to_dict() method.
   > 3. Create GET (list with optional filter) and POST (create with validation) routes in app.py following the existing pattern — thin routes, parameterized SQL, proper error responses with status codes.
   > 4. Add seed data in the _seed_data function in database.py.
   > 5. Write pytest tests covering: list all, filter, create success, create with missing fields, and relevant edge cases.
   >
   > Include naming conventions: snake_case for Python and SQL, consistent JSON error format `{"error": "message"}`, and HTTP status codes 200/201/400/404/409."

3. **Review** the generated `SKILL.md` in `.github/skills/<name>/`. Check:
   - Is the YAML frontmatter `name` reasonable and lowercase-hyphenated?
   - Is the `description` specific enough for accurate auto-matching?
   - Does the step-by-step body match the workflow you described?
   - Are code examples included for the key patterns?

4. **Enhance the skill.** Open the generated `SKILL.md` and ask Copilot in chat:

   > "Review this skill file and add concrete code examples for the route pattern (showing the GET and POST handler structure) and the test pattern (showing the fixture and test class structure). Pull the examples from the existing app.py and test_app.py."

---

## Exercise 3 — Test the Skill

### Goal
Verify the skill works via both auto-matching and explicit invocation.

### Steps

1. **Test auto-matching.** In Agent Mode, ask:

   > "Add a suppliers feature to the application. A supplier has a name, contact_email, and country."

   Copilot should auto-detect your skill based on the description and follow its workflow. Watch for the skill name appearing in the "References" section of the chat response.

2. **Test explicit invocation.** Type `/flask-feature` (or your skill's name) and provide:

   > "categories — a category has a name and description"

3. **Verify.** After each invocation:
   - Does `schema.sql` have a new CREATE TABLE?
   - Does `models.py` have a new dataclass?
   - Does `app.py` have new routes following the existing pattern?
   - Does `test_app.py` have new test cases?
   - Do all tests pass? Run `python -m pytest test_app.py -v`

4. **Compare quality.** Try the same request ("add a suppliers feature") in a fresh chat window **without** the skill loaded (temporarily rename the skill directory). Compare the output quality and consistency.

---

## 📚 Deep Dive — Skill Design Patterns

### Auto-Invocation Control

Two frontmatter properties control how a skill is discovered:

| Property | Default | Effect |
|----------|---------|--------|
| `user-invocable` | `true` | Appears as a `/command` in the chat menu |
| `disable-model-invocation` | `false` | Can be auto-loaded by Copilot based on task relevance |

Common patterns:
- **Default (both omitted):** General-purpose skills — available as `/command` and auto-matched
- **`user-invocable: false`:** Background knowledge skills loaded automatically when relevant but hidden from the menu
- **`disable-model-invocation: true`:** Skills you only want to run on explicit demand

### Skill Locations

| Location | Scope |
|----------|-------|
| `.github/skills/` | Shared with the team via the repo |
| `~/.copilot/skills/` | Personal, available across all your workspaces |

### When Skills Shine

Skills are most valuable when:
- The task involves **multiple coordinated steps** (not just a single file change)
- Your team has **specific patterns** that differ from generic best practices
- The workflow should be **portable** across VS Code, CLI, and the Coding Agent
- You want to **include reference files** alongside the instructions

> **📖 Read more:** [Agent Skills specification](https://agentskills.io/) · [Agent Skills vs. custom instructions](https://code.visualstudio.com/docs/copilot/customization/agent-skills#_agent-skills-vs-custom-instructions)

---

## Checkpoint

Before moving to Module 4, confirm:

- [ ] `.github/skills/<name>/SKILL.md` exists with proper frontmatter
- [ ] The skill includes step-by-step instructions with code examples
- [ ] Auto-matching works — Copilot loads the skill when you request a related task
- [ ] Explicit `/name` invocation works
- [ ] You can explain when to use a skill vs. a prompt file vs. instructions
