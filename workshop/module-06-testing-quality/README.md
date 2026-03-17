# Module 6 — "Test & Quality Engineering"
## Testing Skill, Coverage Agent & Hooks  ·  50 min  ·  IDE

---

## Learning Objectives

By the end of this module you will:

- Create a **testing skill** that encodes your team's pytest patterns and coverage standards.
- Create a **test coverage agent** that analyzes gaps and generates tests to fill them.
- Add **agent hooks** that guarantee formatting and test execution after every code change.
- Understand how skills (patterns) + agents (behavior) + hooks (enforcement) compose into a quality system.

---

## 📚 Teachable Moment — Why a Testing Skill AND Agent?

You've now built skills (Module 3) and agents (Module 4) separately. This module combines them for a real workflow: **automated test coverage improvement**.

Here's how they fit together:

| | Skill | Agent |
|---|---|---|
| **What it provides** | The test patterns: fixtures, test class structure, assertion style, what to cover | The behavior: analyze coverage, find gaps, generate tests, iterate until target met |
| **When it loads** | When the agent (or you) asks for help writing tests | When you switch to the agent |
| **Analogy** | The team's testing playbook | A QA engineer who reads the playbook and executes it |

The skill ensures every generated test follows your team's conventions. The agent ensures it keeps working until coverage reaches the target. Neither alone is sufficient — the skill without the agent just sits there, and the agent without the skill generates inconsistent tests.

### What Coverage Looks Like Now

The current app has 15 tests covering basic happy paths and error cases. But there are coverage gaps:
- No tests for the page routes that query the database (homepage products, orders page JOIN)
- No tests for edge cases like empty database, special characters in product names
- No tests for the `database.py` initialization logic
- No negative tests for invalid price/stock values

> **📖 Read more:** [Agent Skills](https://code.visualstudio.com/docs/copilot/customization/agent-skills) · [Custom Agents](https://code.visualstudio.com/docs/copilot/customization/custom-agents)

---

## Exercise 1 — Create a Testing Skill

### Goal
Build a skill that encodes your project's pytest patterns and testing standards.

### Steps

1. **Type `/create-skill`** in Agent Mode chat.

2. **Describe the skill in natural language:**

   > "Create a skill for writing pytest tests for our Flask + SQLite application. The skill should teach Copilot our testing patterns:
   >
   > 1. Use the `client` fixture (Flask test client) and `fresh_db` fixture (temporary database) that already exist in test_app.py.
   > 2. Group related tests in classes named `Test<Entity>API` or `Test<Feature>`.
   > 3. Every test method should have a descriptive name starting with `test_` that explains the scenario.
   > 4. Test both success cases and error cases: missing fields (400), not found (404), conflicts (409).
   > 5. For page routes, assert status code 200 and check that key content appears in the response data.
   > 6. For API routes, always parse the JSON response with `resp.get_json()` and assert on specific field values, not just status codes.
   > 7. Use `client.get()` and `client.post(..., json={})` — never use raw string bodies.
   > 8. Don't mock the database — we use a real temporary SQLite database via the `fresh_db` fixture."

3. **Review** the generated skill. Check:
   - Does the `description` mention pytest and Flask testing? (Needed for auto-matching)
   - Does the body include code examples of the test class structure and fixture usage?
   - Does it reference `test_app.py` for existing patterns?

4. **Enhance if needed.** Ask Copilot:

   > "Add a concrete code example of a test class showing the fixture usage, a happy-path test, and an error-case test. Pull the example from the existing `TestProductsAPI` class in test_app.py."

---

## Exercise 2 — Create a Test Coverage Agent

### Goal
Build an agent that analyzes test coverage, identifies gaps, and generates tests until a target is met.

### Steps

1. **Type `/create-agent`** in Agent Mode chat.

2. **Describe the agent:**

   > "Create a custom agent called 'Coverage Engineer' that improves test coverage for our Python application. It should:
   >
   > 1. Run `python -m pytest test_app.py --cov=. --cov-report=term-missing` to get current coverage
   > 2. Analyze the output to identify uncovered lines and functions
   > 3. Prioritize: untested routes first, then untested error paths, then edge cases
   > 4. Generate tests for the highest-priority gap, following the testing skill's patterns
   > 5. Run the test suite to verify new tests pass
   > 6. Repeat from step 1 until coverage reaches 90% or there are no significant gaps left
   >
   > Tools needed: edit, search, read, runCommands, runTests. The agent should use the testing skill for test patterns."

3. **Review** the generated agent. Verify:
   - It has iterative instructions (run coverage → analyze → generate → verify → repeat)
   - It includes `runCommands` and `runTests` in the tools list
   - The instructions reference using the testing skill

4. **Consider adding a model preference.** For iterative test generation, a fast model works well since the tasks are narrow:

   ```yaml
   model: ['Claude Sonnet 4 (copilot)']
   ```

---

## Exercise 3 — Run the Coverage Loop

### Goal
Use your new skill + agent to measurably improve test coverage.

### Steps

1. **Check current baseline.** Run manually first to see where you stand:

   ```bash
   python -m pytest test_app.py --cov=. --cov-report=term-missing -q
   ```

   Note the coverage percentage and which lines are uncovered.

2. **Switch to the Coverage Engineer agent** from the agents dropdown.

3. **Start the loop:**

   > "Analyze our test coverage and generate tests to improve it. Target: 90% coverage across app.py and database.py. Follow the testing skill's patterns."

4. **Observe the agent working:**
   - It runs `pytest --cov` and reads the report
   - It identifies uncovered lines (e.g., page routes querying the database, edge cases in `create_order`)
   - It generates test methods following your skill's patterns (class structure, fixture usage, assertion style)
   - It runs tests to verify they pass
   - It loops — running coverage again, finding the next gap

5. **Review the generated tests.** After the agent finishes:
   - Are tests grouped in appropriate classes?
   - Do they follow the patterns from your testing skill?
   - Are they testing meaningful behavior (not just exercising lines)?
   - Run `python -m pytest test_app.py -v` to see the full suite

6. **Check final coverage:**

   ```bash
   python -m pytest test_app.py --cov=. --cov-report=term-missing -q
   ```

   Compare before vs. after. You should see a significant improvement.

---

## Exercise 4 — Add Quality Hooks

### Goal
Now that you have a testing skill and coverage agent producing tests, add **hooks** that guarantee formatting and test execution happen after every agent edit — automatically and deterministically.

### 📚 Why Hooks Belong Here

Your Coverage Engineer agent generates tests, and your skills ensure consistent patterns. But what about the code the agent edits along the way? What if it leaves formatting inconsistencies? What if a change breaks an existing test and the agent doesn't notice?

**Hooks** solve this. They are shell commands that run at specific **agent lifecycle points** — deterministically, regardless of what the AI decides to do. The AI might forget to format code, but a post-edit hook running `ruff format` never forgets.

| | Skills | Agents | Hooks |
|---|---|---|---|
| **What it controls** | Patterns to follow | Behavior and workflow | Guaranteed shell commands |
| **Deterministic?** | No — AI follows "best effort" | No — AI decides its steps | **Yes** — always runs at the lifecycle point |
| **Analogy** | The playbook | The player | The referee |

> **📖 Read more:** [Hooks in VS Code](https://code.visualstudio.com/docs/copilot/customization/hooks)

### Steps

1. **Create a formatting hook.** Type `/create-hook` in Agent Mode:

   > "Create a hook that runs `ruff format` on any Python file after the agent edits it. It should only trigger for .py files."

   Review the generated hook configuration. It should specify a `post-edit` lifecycle event with a file pattern.

2. **Create a test-running hook.** Type `/create-hook`:

   > "Create a hook that runs `python -m pytest test_app.py -x --tb=short` after the agent finishes editing any Python source file (not test files themselves). This ensures we catch regressions immediately."

3. **Test the hooks end-to-end.** Switch to Agent Mode and ask:

   > "Add a `PATCH /api/orders/<id>` endpoint that updates the order status. Include validation that the new status is one of: pending, confirmed, shipped, delivered, cancelled."

   Watch the terminal output as the agent works:
   - After each file edit, `ruff format` runs automatically on the changed file
   - After source file edits, `pytest` runs and catches any regressions
   - If a test fails, the agent sees the failure output and fixes it

4. **Observe the guarantee.** The agent might generate code that isn't perfectly formatted — the hook fixes it. The agent might not run tests after every change — the hook forces it. This is the enforcement layer that makes the skill + agent combination production-grade.

### Hook Lifecycle Events

Hooks can fire at different points:
- **Post-edit**: after the agent edits a file
- **Pre-command**: before the agent runs a terminal command
- **Post-command**: after a terminal command completes

### Agent-Scoped Hooks

Hooks can also be scoped to a specific agent via the `hooks` frontmatter property. For example, you could add hooks to your Coverage Engineer agent:

```yaml
---
name: Coverage Engineer
tools: ['edit', 'search', 'read', 'runCommands', 'runTests']
hooks:
  - event: post-edit
    command: ruff format ${file}
    pattern: "**/*.py"
---
```

This hook only fires when the Coverage Engineer is active — other agents remain unaffected.

### Community Hooks

Browse [github/awesome-copilot/hooks](https://github.com/github/awesome-copilot/tree/main/hooks) for community examples — secrets scanning, audit logging, dependency checking, and more.

---

## 📚 Deep Dive — The Quality Stack

### Skill + Agent + Hook Composition

This module demonstrates a three-layer quality system you can replicate on your team:

1. **Encode standards in a skill** — the "what" and "how" of your testing practices
2. **Drive execution with an agent** — the "when" and "how much" (iterate until target)
3. **Enforce with hooks** — guarantee formatting and tests run after every edit

Together, these three layers create a self-reinforcing quality system.

### Common Coverage Gaps to Watch For

When reviewing agent-generated tests, check that it found:

| Gap Type | Example |
|----------|---------|
| **Untested routes** | Page routes that query the database (`/`, `/orders`) |
| **Missing error paths** | What happens with invalid JSON, empty body, wrong content type |
| **Edge cases** | Empty database, boundary values (price=0, stock=0), very long strings |
| **Database logic** | `init_db` idempotency, `_seed_data` only runs on empty DB |
| **Integration** | Order creation actually decrements product stock |

### When to Use This Pattern

The skill + agent coverage loop is most valuable on:
- Legacy codebases with low coverage (the agent can rapidly backfill tests)
- Post-refactoring verification (ensure refactored code still has coverage)
- New team members learning test patterns (the skill teaches by example)

### Community Reference

Browse testing-related skills and agents at [github/awesome-copilot/skills](https://github.com/github/awesome-copilot/tree/main/skills) — look for patterns like `webapp-testing`, `github-actions-debugging`, and other quality-focused skills.

> **📖 Read more:** [How Copilot uses skills](https://code.visualstudio.com/docs/copilot/customization/agent-skills#_how-copilot-uses-skills) · [Custom agents](https://code.visualstudio.com/docs/copilot/customization/custom-agents)

---

## Checkpoint

Before moving to Module 7, confirm:

- [ ] `.github/skills/` contains a testing skill with pytest patterns and code examples
- [ ] `.github/agents/` contains a Coverage Engineer agent with iterative instructions
- [ ] The agent successfully generated new tests that pass
- [ ] Coverage improved measurably from the baseline
- [ ] At least one post-edit hook runs automatically (formatting or testing)
- [ ] You can explain how skills (patterns) + agents (behavior) + hooks (enforcement) compose together
