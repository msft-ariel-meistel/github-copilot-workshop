# Module 2 — "Task Automation"
## Prompt Files & Vision  ·  45 min  ·  IDE

---

## Learning Objectives

By the end of this module you will:

- Understand the difference between **prompt files** (on-demand, user-invoked) and **instructions** (always-on, automatic).
- Create reusable prompt files that appear as `/slash-commands` in chat.
- Use **Agent Mode vision** to generate code from a wireframe image.

---

## 📚 Teachable Moment — Prompt Files vs. Instructions

In Module 1 you created instructions — always-on context that Copilot includes in every request. **Prompt files are different**: they are on-demand task templates that you invoke explicitly via `/slash-commands`.

Think of instructions as your team's coding standards posted on the wall. Prompt files are the runbooks you pull out when performing a specific task.

| Aspect | Instructions | Prompt Files |
|--------|-------------|-------------|
| **When applied** | Every request (automatic) | When you invoke `/name` (manual) |
| **Purpose** | Coding standards, project context | Task templates, workflows |
| **Analogy** | Standards on the wall | Runbook for a specific job |
| **File extension** | `.instructions.md` | `.prompt.md` |
| **Location** | `.github/instructions/` | `.github/prompts/` |

A prompt file consists of:
- **YAML frontmatter**: `description`, `agent` (ask/agent/plan or a custom agent name), `tools`, `model`
- **Markdown body**: the task instructions, context references, and expected output format

> **📖 Read more:** [Use prompt files in VS Code](https://code.visualstudio.com/docs/copilot/customization/prompt-files)

---

## Exercise 1 — Create a Route Scaffolding Prompt

### Goal
Create a prompt file that scaffolds a new Flask API endpoint when invoked.

### Steps

1. **Type `/create-prompt`** in Agent Mode chat.

2. **Describe the task in natural language:**

   > "Create a prompt that scaffolds a new Flask API endpoint. When invoked, it should ask the user for the resource name (e.g., 'suppliers'), then generate a GET (list all) route and a POST (create one) route in app.py, add corresponding pytest tests in test_app.py, and add seed data in database.py. The generated code should follow the patterns already in the codebase."

3. Copilot will generate a `.prompt.md` file in `.github/prompts/`. **Review it:**
   - Does the frontmatter include `agent: agent` and relevant tools?
   - Does the body reference the existing code patterns via `#file` links?
   - Is the description clear enough to appear helpfully in the `/` menu?

4. **Test the prompt.** Type `/add-endpoint` (or whatever you named it), then provide "suppliers" as the resource name. Watch Copilot generate the route, tests, and seed data.

5. **Verify.** Run `python -m pytest test_app.py -v` to confirm the new tests pass.

---

## Exercise 2 — Create a Code Review Prompt

### Goal
Create a prompt that analyzes the codebase for DRY violations and produces a structured report.

### Steps

1. **Type `/create-prompt`** in chat.

2. **Describe:**

   > "Create a prompt that analyzes the current codebase for DRY (Don't Repeat Yourself) violations. It should scan all Python files, categorize findings by severity — critical (identical logic blocks), moderate (similar patterns that could be abstracted), and minor (repeated magic values or strings). For each finding, suggest a specific refactoring with before/after code examples. Use ask mode — this should be read-only analysis, no edits."

3. **Review** the generated file. Note the `agent: ask` in the frontmatter — this ensures Copilot only reads, doesn't modify.

4. **Test it.** Run your new `/code-review` prompt (or similar name) and evaluate the output. Does the structured severity format make the findings actionable?

> **💡 Inspiration:** The [awesome-copilot](https://github.com/github/awesome-copilot) repo contains community prompt examples you can browse for patterns.

---

## Exercise 3 — Create a Handoff Prompt

### Goal
Create a prompt that captures session context for transferring work between chat sessions.

### Steps

1. **Type `/create-prompt`** in chat.

2. **Describe:**

   > "Create a prompt that generates a structured handoff document summarizing the current chat session. It should capture: (1) What was accomplished — list all changes made with file paths, (2) What's in-flight — partially completed work, (3) Known issues — problems found but not fixed, (4) Key decisions — design choices and rationale, (5) Explicit next steps — numbered and actionable. Use ask mode so it doesn't modify files."

3. **Test it.** After working on a task in Agent Mode, run your `/handoff` prompt. Review the summary — is it detailed enough for a fresh session to continue?

4. **Practice the transfer.** Open a new chat (`Ctrl+L`), paste the handoff document, and ask Copilot to continue from where you left off. Observe whether context transfers cleanly.

> **💡 Why this matters:** Long chat sessions degrade output quality. A well-crafted handoff prompt lets you start fresh without losing progress.

---

## Exercise 4 — Vision: Generate Code from a Wireframe

### Goal
Use Agent Mode's vision capability to generate a complete page from a wireframe image — a route, a template, and working code — all from a picture.

### What is Vision?

Agent Mode can interpret images you attach to the chat. It reads the visual layout — headings, fields, buttons, tables, navigation — and generates matching code. This is useful when you have a design mockup or UI sketch and want to turn it into working HTML + Python quickly.

### Steps

1. **Find the wireframe.** Open `images/wireframe.png` in this repo — it's a wireframe of a product detail page.

2. **Attach the image to chat.** In Agent Mode, click the paperclip icon (or drag-and-drop the image into the chat input).

3. **Prompt with context:**

   > "Based on this wireframe, create a Jinja2 template in `templates/product_detail.html` that matches this layout, and add a Flask route in `app.py` at `/products/<id>` that queries the product from the database and renders the template. The product has fields: name, category, price, stock, and image. Use the existing route patterns in `app.py` and extend `base.html`."

4. **Review what Copilot generates:**
   - Does the template match the wireframe layout?
   - Does the route follow the existing thin-route pattern (parameterized SQL, try/finally)?
   - Does it extend `base.html` for consistent navigation?

5. **Test it.** Run the app and visit `http://localhost:5000/products/1` — you should see the product detail page matching the wireframe.

6. **Run tests** to ensure nothing broke: `python -m pytest test_app.py -v`

> **📖 Read more:** Vision support is part of Agent Mode's multimodal capabilities. It works with screenshots, wireframes, diagrams, and any image you attach to chat.

---

## 📚 Deep Dive — Prompt Files & Agent Mode

### Context References

You can guide Agent Mode with precise context:

- `#file:app.py` — include a specific file
- `#file:app.py:15-45` — include specific lines
- `#folder:templates` — include all files in a folder
- `#selection` — include your currently selected code
- `#codebase` — let Copilot search the whole workspace (smart retrieval)

These references help Copilot focus on the right parts of your codebase. Use them instead of pasting code — `#file` always loads the latest version.

### Context Window Management

Every session has a finite context window. As conversations grow, quality degrades. Watch for:
- Copilot "forgetting" earlier decisions
- Responses becoming less specific
- The AI contradicting its own prior output

**The fresh-context principle:** A clear 3-sentence prompt in a fresh window often outperforms a 50-message conversation. When in doubt, use the `/handoff` prompt from Exercise 3, then start fresh.

### Agent Mode Lifecycle

When you use Agent Mode (for prompts or vision), here's what happens under the hood:

1. **Analysis**: Copilot reads relevant files (and images) and understands the request
2. **Planning**: It determines which files to create/modify and what terminal commands to run
3. **Execution**: It makes changes, runs commands (like tests), and reads output
4. **Iteration**: If something fails (tests, lint), it fixes and re-runs
5. **Completion**: It presents all changes for your review

---

## Checkpoint

Before moving to Module 3, confirm:

- [ ] `.github/prompts/` contains at least 3 prompt files (route scaffolding, code review, handoff)
- [ ] All appear as `/slash-commands` when you type `/` in chat
- [ ] You've successfully invoked a prompt to scaffold a route and tests pass
- [ ] You've used `/handoff` to transfer context between sessions
- [ ] You've generated a page from a wireframe image using Agent Mode vision
