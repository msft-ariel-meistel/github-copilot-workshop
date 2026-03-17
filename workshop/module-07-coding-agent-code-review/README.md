# Module 7 — "The Autonomous Engineer"
## Copilot Coding Agent & Code Review  ·  60 min  ·  Cloud

---

## Learning Objectives

By the end of this module you will:

- Use the **Copilot Coding Agent (CCA)** to implement a feature from a GitHub issue.
- Understand **Mission Control** and how to monitor agent sessions.
- Enable **Copilot Code Review** on a pull request and see instruction-aware feedback.
- Know when to use CCA (async, cloud) vs. local Agent Mode.

---

## 📚 Teachable Moment — From IDE to Cloud

In Modules 1–6, you worked with Copilot in the IDE — interactive, synchronous, under your direct control. Now we move to **cloud-based autonomous development**.

### Copilot Coding Agent (CCA)

CCA is an **autonomous AI agent that runs in the cloud**. You assign a GitHub issue to Copilot, and it:

1. Creates a feature branch
2. Opens an agentic session (visible in Mission Control)
3. Reads your custom instructions, skills, and codebase
4. Writes code, runs tests, iterates on failures
5. Creates a pull request for your review

Key difference from local Agent Mode: CCA is **asynchronous**. You assign the issue and go do other work. CCA works in the background and pings you when the PR is ready.

### Copilot Code Review

AI-powered code review on pull requests. It can:
- Review against your custom instructions (from Module 1)
- Integrate with CodeQL for security findings
- Provide both high-level summary and line-specific comments
- Be configured to auto-run on PR creation

> **📖 Read more:** [Copilot Coding Agent](https://docs.github.com/en/copilot/using-github-copilot/coding-agent) · [Copilot Code Review](https://docs.github.com/en/copilot/using-github-copilot/code-review/using-copilot-code-review)

---

## Exercise 1 — Set Up the GitHub MCP Server

### Goal
Connect Copilot to the GitHub API so you can create issues and interact with PRs directly from chat — which you'll need for the CCA exercises that follow.

### Why GitHub MCP?

The Copilot Coding Agent works through GitHub issues and PRs. To assign issues to CCA, review PRs, and monitor agent sessions, you'll be working with GitHub constantly in this module. The GitHub MCP server lets Copilot do this natively from chat — no browser tab-switching needed.

### Steps

1. **Install the GitHub MCP server.** The GitHub MCP server runs as a **remote server** — no Docker or local process needed. Set it up via:

   - Open Command Palette (`Ctrl+Shift+P`) → type **"MCP: Add Server"**
   - Select **"GitHub"** from the list
   - Follow the authentication prompt — sign in to GitHub when the browser opens

   Alternatively, you can add it manually to `.vscode/mcp.json`:

   ```json
   {
     "servers": {
       "github": {
         "type": "remote",
         "url": "https://api.githubcopilot.com/mcp/",
         "headers": {
           "X-MCP-Toolsets": "all"
         }
       }
     }
   }
   ```

   > **Note:** The `"type": "remote"` means the server runs on GitHub's infrastructure — you don't need Docker or any local server process. The `X-MCP-Toolsets: all` header enables the full set of GitHub tools (issues, PRs, code search, repos).

2. **Verify the connection.** In Agent Mode, ask:

   > "List my GitHub repositories."

   Copilot should call the GitHub MCP tools and return your repos.

3. **Explore the empty repo.** Since this is a fresh workshop repo with no issues or PRs yet, try:

   > "What branches exist in this repository?"

   > "Show me the most recent commits."

   These read-only queries confirm the connection works before you start creating issues in the next exercise.

> **📖 Read more:** [GitHub MCP practical guide](https://github.blog/ai-and-ml/generative-ai/a-practical-guide-on-how-to-use-the-github-mcp-server/)

---

## Exercise 2 — Create an Issue and Assign to CCA

### Goal
Create a well-specified GitHub issue and assign it to the Copilot Coding Agent.

### Steps

1. **Create a CCA-ready issue.** Write a GitHub issue with a clear specification. CCA works best when the issue tells it exactly what to build, how to verify it, and which existing code to follow. Structure your issue with these sections:

   - **Title:** Clear, action-oriented (e.g., "Add product categories with CRUD endpoints")
   - **Background:** Brief context about the project
   - **Requirements:** Specific, numbered list of what to implement
   - **Acceptance Criteria:** How to verify success (tests to pass, endpoints to work)
   - **Files to Reference:** Key files the agent should study (app.py, test_app.py, schema.sql)

   Example issue body:

   > **Background:** This is a Flask + SQLite workshop application with products and orders.
   >
   > **Requirements:**
   > 1. Add a `categories` table to `schema.sql` with columns: id, name, description, created_at
   > 2. Add a Category dataclass to `models.py`
   > 3. Add GET /api/categories and POST /api/categories routes to `app.py`
   > 4. Add seed data for 3-4 categories in `database.py`
   > 5. Add pytest tests in `test_app.py` matching the existing test patterns
   >
   > **Acceptance Criteria:**
   > - All existing tests continue to pass
   > - New category endpoints return proper JSON responses
   > - POST validates required fields and returns 400 for invalid input
   >
   > **Reference:** Follow patterns in `app.py` (thin routes, parameterized SQL, consistent error format)

2. **Assign the issue to Copilot.** In the issue sidebar, assign it to **Copilot** (the bot user).

3. **Monitor in Mission Control.** Navigate to your repository's Copilot tab or the Mission Control dashboard. Watch:
   - The agentic session starting
   - Files being read and modified
   - Terminal commands executing (tests, lint)
   - Iterations when something fails

4. **Wait for the PR.** CCA will create a pull request when it's done. This may take a few minutes.

---

## Exercise 3 — Review the CCA-Generated PR

### Goal
Evaluate the quality of code generated by the autonomous agent.

### Steps

1. **Open the PR** created by CCA.

2. **Check instruction adherence.** Does the generated code follow:
   - The coding standards from your `copilot-instructions.md` (Module 1)?
   - The project patterns (thin routes, parameterized SQL)?
   - The naming conventions from your instructions?

3. **View the session.** Scroll down on the PR and click **"View Session"** to see the full agentic session — every decision, file read, and command the agent ran.

4. **Request Copilot Code Review.** On the PR page, click the "Reviewers" section and request a review from **Copilot**. Observe:
   - Does the review catch any real issues?
   - Does it reference your custom instructions in its feedback?
   - Are the suggestions actionable?

5. **Iterate if needed.** If the PR needs changes, comment on the PR with specific feedback. If CCA is still active, it will attempt to address your comments.

---

## Exercise 4 — Parallel Experimentation (Optional)

### Goal
See how CCA can explore multiple solutions simultaneously.

### Steps

1. **Create 2–3 variations** of the same feature as separate GitHub issues, but with slightly different constraints:

   - Issue A: "Add categories — keep it simple, just name and description"
   - Issue B: "Add categories with a hierarchical parent_category_id for nested categories"
   - Issue C: "Add categories with a many-to-many relationship to products via a junction table"

2. **Assign all to Copilot.** CCA will work on each in parallel, creating separate PRs.

3. **Compare the PRs.** Which approach is best for your project? Review code quality, architecture decisions, and test coverage across the variants.

---

## 📚 Deep Dive — When CCA vs. Local Agent Mode

| Aspect | Local Agent Mode | Copilot Coding Agent |
|--------|-----------------|---------------------|
| **Execution** | Synchronous, in your IDE | Asynchronous, in the cloud |
| **Control** | Interactive — you see every step | Fire-and-forget — review the PR |
| **Best for** | Exploratory work, iterative design | Well-specified, independent tasks |
| **Context** | Your open files + workspace | Full repository + instructions + skills |
| **Cost** | Included in Copilot subscription | Premium request usage |

### Copilot Memory

CCA can deduce and store useful information about your repository, improving quality across sessions. This means the more CCA works on your repo, the better it gets.

> **📖 Read more:** [About Copilot Memory](https://docs.github.com/en/copilot/concepts/agents/copilot-memory)

### Self-Healing DevOps (Concept)

An advanced pattern: configure your CI to automatically create GitHub issues when tests fail. Assign those issues to Copilot. CCA analyzes the failure, writes a fix, and creates a PR — all without human intervention. Teach this to your team as a future goal.

---

## Checkpoint

Workshop complete! Confirm:

- [ ] GitHub MCP server is configured and you can interact with GitHub from chat
- [ ] You created a well-specified GitHub issue and assigned it to Copilot
- [ ] CCA created a PR with code that follows your custom instructions
- [ ] You requested a Copilot Code Review and received instruction-aware feedback
- [ ] You can explain when to use CCA vs. local Agent Mode for a given task
