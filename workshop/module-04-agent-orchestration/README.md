# Module 4 — "Agent Orchestration"
## Custom Agents, Subagents & Handoffs  ·  50 min  ·  IDE

---

## Learning Objectives

By the end of this module you will:

- Create **custom agents** with specific tool restrictions and personas.
- Understand and implement **two orchestration patterns**: subagent delegation and handoff chains.
- Build a coordinator/worker system where a main agent delegates research to subagents.
- Build a sequential handoff chain where each agent hands off to the next with user review.
- Know when to use each pattern.

---

## 📚 Teachable Moment — What Are Custom Agents?

Custom agents give the AI a **specific persona and constrained set of tools** for a particular role. Think of them as hiring specialists:

- A **planning agent** that only has read-only tools — it can analyze but can't accidentally modify code.
- An **implementation agent** with full edit access and terminal.
- A **security reviewer** that focuses only on vulnerabilities.

Each agent is defined in a `.agent.md` file with YAML frontmatter specifying `description`, `tools`, `model`, and optionally `agents` (allowed subagents) and `handoffs` (next-step suggestions).

> **📖 Read more:** [Custom agents in VS Code](https://code.visualstudio.com/docs/copilot/customization/custom-agents)

### The Two Orchestration Patterns

This is the core concept of this module. There are two fundamentally different ways to compose agents:

#### Pattern A: Subagent Delegation (Coordinator/Worker)

A **coordinator agent** delegates subtasks to **subagents** during a single session. The subagent runs in isolated context, does its work, and returns results to the coordinator. The user sees subagent work as collapsible tool calls.

**Analogy:** A tech lead who asks a team member to research something and report back, then continues their own work with the findings.

**When to use:** Parallel research, codebase analysis, independent subtasks that shouldn't pollute the main context.

```
┌─────────────────────────┐
│   Coordinator Agent     │
│                         │
│  1. Analyze request     │
│  2. Delegate research ──┼──► [Subagent: Research]
│  3. Receive findings    │         └─► returns summary
│  4. Delegate planning ──┼──► [Subagent: Plan]
│  5. Receive plan        │         └─► returns plan
│  6. Execute plan        │
└─────────────────────────┘
```

#### Pattern B: Handoff Chain (Sequential)

An agent completes its task and then presents a **handoff button** — a suggested next agent with a pre-filled prompt. The user reviews the current agent's output before deciding to continue.

**Analogy:** An assembly line where each station does its job and passes the work to the next, with a quality inspector (you) between each station.

**When to use:** Sequential workflows where user review between steps is valuable — plan → implement → verify.

```
┌────────────┐   handoff   ┌────────────┐   handoff   ┌────────────┐
│  Analyzer  │ ──button──► │   Fixer    │ ──button──► │  Verifier  │
│ (read-only)│   (user     │  (editing) │   (user     │  (testing) │
│            │   clicks)   │            │   clicks)   │            │
└────────────┘             └────────────┘             └────────────┘
```

> **📖 Read more:** [Subagents in VS Code](https://code.visualstudio.com/docs/copilot/agents/subagents) · [Handoffs](https://code.visualstudio.com/docs/copilot/customization/custom-agents#_handoffs)

---

## Exercise A — Coordinator/Worker with Subagents (15 min)

### Goal
Build a "Feature Builder" coordinator that delegates research and planning to specialized worker subagents before implementing.

### Steps

1. **Create the worker agents.** Use `/create-agent` twice:

   **Research agent:**
   > "Create a custom agent called 'Research' that analyzes codebases. It should have read-only tools only (search, read). Set `user-invocable: false` so it only appears as a subagent, not in the agents dropdown. It should analyze code structure, find existing patterns, identify reusable utilities, and return a structured summary of findings."

   **Plan agent:**
   > "Create a custom agent called 'Plan' that creates implementation plans. It should have read-only tools only (search, read). Set `user-invocable: false`. It should take requirements and research findings, then produce a step-by-step implementation plan with specific files to create/modify, functions to write, and test cases needed."

2. **Create the coordinator agent.** Use `/create-agent`:

   > "Create a custom agent called 'Feature Builder' that coordinates feature development. It should have tools: agent, edit, search, read, runCommands, and runTests. It should list Research and Plan as allowed subagents via `agents: ['Research', 'Plan']`. Its instructions should tell it to:
   > 1. Run the Research subagent to analyze the codebase for existing patterns and similar features
   > 2. Run the Plan subagent to create an implementation plan based on research findings
   > 3. If the plan references existing patterns, run Research again to gather specific code examples
   > 4. Implement the feature following the plan"

3. **Review the generated files** in `.github/agents/`. Verify:
   - Worker agents have `user-invocable: false`
   - Worker agents have only read-only tools
   - Coordinator has `agents: ['Research', 'Plan']` in frontmatter
   - Coordinator has editing tools plus the `agent` tool (required for subagent invocation)

4. **Test it.** Select the **Feature Builder** agent from the agents dropdown and ask:

   > "Add a product categories feature. Categories should have a name and description. Products should have an optional category_id foreign key linking to categories."

5. **Observe** the subagent delegation:
   - The Research subagent analyzing the codebase (collapsible in the chat)
   - The Plan subagent creating a structured plan
   - The coordinator implementing the plan
   - Expand the subagent calls to see their isolated work

---

## Exercise B — Sequential Handoff Chain (15 min)

### Goal
Build a 3-agent chain: Analyze → Fix → Verify, with handoff buttons between each step so you review before proceeding.

### Steps

1. **Create the Analyzer agent.** Use `/create-agent`:

   > "Create a custom agent called 'Code Analyzer' with read-only tools (search, read). Its job is to review Python code for quality issues: missing type hints, functions without docstrings, duplicated logic, inconsistent error handling, and potential bugs. It should output a numbered list of findings with severity (critical/moderate/minor) and specific file:line references.
   >
   > Add a handoff to an agent called 'fix-agent' with label 'Fix Identified Issues' and prompt 'Fix the issues identified in the analysis above. Address critical issues first, then moderate, then minor.'"

2. **Create the Fix agent.** Use `/create-agent`:

   > "Create a custom agent called 'Fix Agent' with editing tools (edit, search, read, runCommands). Its job is to implement code fixes based on analysis findings. It should fix each issue one at a time, in priority order.
   >
   > Add a handoff to an agent called 'verify-agent' with label 'Verify Fixes' and prompt 'Run the test suite and verify that all fixes are correct. Check that no existing tests broke and the code follows project conventions.'"

3. **Create the Verify agent.** Use `/create-agent`:

   > "Create a custom agent called 'Verify Agent' with read-only and testing tools (search, read, runCommands, runTests). Its job is to run the test suite, check for regressions, and verify that fixes follow the project's coding standards from copilot-instructions.md. Report pass/fail status for each fix."

4. **Test the chain.** Select **Code Analyzer** from the agents dropdown and ask:

   > "Analyze app.py for code quality issues."

5. **Follow the handoff chain:**
   - Review the Analyzer's findings
   - Click the **"Fix Identified Issues"** handoff button
   - Review the Fix Agent's changes
   - Click the **"Verify Fixes"** handoff button
   - Review the Verify Agent's test results

6. **Reflect:** How did the handoff pattern give you control that subagents don't? When would you prefer handoffs vs. subagents?

---

## 📚 Deep Dive — Agent Design Patterns

### Controlling Agent Visibility

| Property | Effect |
|----------|--------|
| `user-invocable: false` | Hidden from agents dropdown, only accessible as subagent |
| `disable-model-invocation: true` | Other agents can't auto-delegate to it — explicit user selection only |
| `agents: ['A', 'B']` | Coordinator can only delegate to listed subagents |
| `agents: []` | Agent cannot use any subagents |

### Advanced: Multi-Perspective Code Review

The subagent docs describe a powerful pattern — running multiple review perspectives **in parallel**. Each subagent approaches the code fresh, without being anchored by what other perspectives found. This gives unbiased, independent analysis from each lens.

> **📖 Read more:** [Multi-perspective code review pattern](https://code.visualstudio.com/docs/copilot/agents/subagents#_multi-perspective-code-review)

---

## Exercise C (Extra) — Build a Multi-Perspective Code Reviewer with Model Selection

### Goal
Build a coordinator agent that delegates code review to 4 specialized subagents running in parallel, each with a model selected to match its specific task.

### Why This Matters
Not all review tasks need the same model. A security reviewer needs deep reasoning to catch subtle vulnerabilities — a fast, cheap model might miss them. A code quality reviewer checking naming and duplication is a simpler pattern-matching task — an expensive reasoning model wastes budget. Matching the right model to the right task saves cost while improving quality.

### Model Selection Guide

Before building the agents, understand the model categories available in GitHub Copilot:

| Category | What it's good at | Example models | Premium multiplier |
|----------|------------------|----------------|-------------------|
| **Deep reasoning** | Complex problem-solving, multi-step analysis, architecture decisions, subtle bug detection | Claude Opus 4.6 (3x), GPT-5.4 (1x), Gemini 3 Pro (1x) | 1x–3x |
| **General-purpose coding** | Balanced quality/speed, standard code generation, explanations | Claude Sonnet 4.6 (1x), GPT-5.1 (1x) | 1x |
| **Fast & lightweight** | Simple pattern matching, quick checks, repetitive tasks | Claude Haiku 4.5 (0.33x), Gemini 3 Flash (0.33x), Grok Code Fast 1 (0.25x) | 0.25x–0.33x |

> **📖 Source:** [AI model comparison](https://docs.github.com/en/copilot/reference/ai-models/model-comparison) · [Model multipliers](https://docs.github.com/en/copilot/reference/ai-models/supported-models#model-multipliers)

### Step 1 — Create the 4 Specialist Subagents

Create each agent using `/create-agent`. For each one, pay attention to the `model` property — the rationale for each choice is explained.

**1. Security Reviewer**

> "Create a custom agent called 'Security Reviewer'. Set `user-invocable: false`. Tools: search, read only. Its job is to review Python code for security issues: SQL injection risks (are all queries parameterized?), input validation gaps (is user input sanitized before use?), information disclosure (do error messages leak internal details?), unsafe deserialization, and path traversal risks. Output findings as a numbered list with severity (critical/high/medium/low) and specific file:line references."

**Model choice: Deep reasoning** — Security analysis requires understanding data flow across multiple functions, reasoning about what an attacker could exploit, and catching subtle issues like TOCTOU races. A fast model will miss non-obvious injection vectors.

```yaml
model: ['Claude Opus 4.6 (copilot)', 'GPT-5.4 (copilot)']
```

**2. Correctness Reviewer**

> "Create a custom agent called 'Correctness Reviewer'. Set `user-invocable: false`. Tools: search, read only. Its job is to find logic errors, unhandled edge cases, off-by-one errors, potential null/None reference issues, incorrect type conversions, and missing error handling. For each finding, explain the specific scenario where the bug would manifest."

**Model choice: Deep reasoning** — Correctness analysis requires mental simulation of code paths, reasoning about what happens with unusual inputs (empty lists, None values, concurrent access), and tracing logic across function boundaries. This is genuine multi-step reasoning work.

```yaml
model: ['GPT-5.4 (copilot)', 'Claude Opus 4.6 (copilot)']
```

**3. Code Quality Reviewer**

> "Create a custom agent called 'Code Quality Reviewer'. Set `user-invocable: false`. Tools: search, read only. Its job is to check readability (clear names, consistent style), duplication (repeated code blocks that should be extracted), complexity (functions doing too many things), and naming consistency (do similar concepts use similar names?). Suggest specific improvements."

**Model choice: Fast & lightweight** — Code quality review is primarily pattern matching: spotting duplicated blocks, checking naming conventions, identifying long functions. These are surface-level observations that don't require deep reasoning chains. A fast model handles this well and saves budget.

```yaml
model: ['Claude Haiku 4.5 (copilot)', 'Gemini 3 Flash (copilot)']
```

**4. Architecture Reviewer**

> "Create a custom agent called 'Architecture Reviewer'. Set `user-invocable: false`. Tools: search, read only. Its job is to verify that the code follows the project's established patterns: thin routes (no business logic in route handlers), consistent error response format, proper separation of concerns (database logic vs. route logic), and adherence to the conventions in copilot-instructions.md. Flag deviations from established patterns."

**Model choice: General-purpose** — Architecture review needs to understand the project's patterns and compare new code against them. It's more than simple pattern matching (needs to understand intent), but doesn't require the deep multi-step reasoning of security analysis. A balanced model is the right fit.

```yaml
model: ['Claude Sonnet 4.6 (copilot)', 'GPT-5.1 (copilot)']
```

### Step 2 — Create the Coordinator

Use `/create-agent`:

> "Create a custom agent called 'Thorough Reviewer' that coordinates a multi-perspective code review. Tools: agent, read, search. List allowed subagents: `agents: ['Security Reviewer', 'Correctness Reviewer', 'Code Quality Reviewer', 'Architecture Reviewer']`.
>
> Instructions: When asked to review code, run all 4 subagents in parallel on the same code. After all complete, synthesize their findings into a single prioritized report organized by severity. Note which issues are critical (must fix) vs. improvements (nice to have). Acknowledge what the code does well — don't only list problems."

For the coordinator model, use a **general-purpose** model — it needs to read 4 reports and synthesize them, which requires comprehension but not deep code analysis:

```yaml
model: ['Claude Sonnet 4.6 (copilot)', 'GPT-5.1 (copilot)']
```

### Step 3 — Test It

1. **Switch to the Thorough Reviewer** from the agents dropdown.

2. **Run a review:**

   > "Review app.py thoroughly."

3. **Observe the parallel execution.** You should see 4 collapsible subagent calls in the chat — each running independently. Expand them to see each specialist's focused analysis.

4. **Evaluate the synthesis:** Does the coordinator's summary correctly prioritize security issues over style nits? Does it deduplicate overlapping findings?

5. **Compare the cost impact.** Because you used cheap models (0.25x–0.33x multiplier) for the simple tasks and expensive models (1x–3x) only where deep reasoning was needed, the total cost is significantly lower than running all 4 perspectives on an expensive model.

### Step 4 — Reflect

Think about how this pattern applies to your real team:

- What review perspectives does your team care about? (Performance? Accessibility? Compliance?)
- Which of those need deep reasoning vs. simple pattern matching?
- Could you add specialist subagents for your domain?

### Model Selection Per Agent

Different agents can use different models. Workers handling simple tasks can use faster/cheaper models:

```yaml
# Worker agent — use a fast model for narrow tasks
model: ['Claude Haiku 4.5 (copilot)', 'Gemini 3 Flash (Preview) (copilot)']
```

**Try it:** Pick one of your agents from Exercise A or B and set a `model` property in its frontmatter. Run the same task with two different models — compare reasoning depth, code quality, and speed. Which model fits which agent role best?

### Community Reference

Browse agent examples at [github/awesome-copilot/agents](https://github.com/github/awesome-copilot/tree/main/agents) for inspiration — Defender Scout, Terraform validators, documentation generators, and more.

> **📖 Read more:** [Orchestration patterns](https://code.visualstudio.com/docs/copilot/agents/subagents#_orchestration-patterns) · [Coordinator and worker pattern](https://code.visualstudio.com/docs/copilot/agents/subagents#_coordinator-and-worker-pattern)

---

## Checkpoint

Before moving to Module 5, confirm:

- [ ] `.github/agents/` contains at least 4 agent files (coordinator + 2 workers + analyzer/fixer/verifier chain)
- [ ] Worker agents have `user-invocable: false` and read-only tools
- [ ] Coordinator agent can delegate to subagents (you observed collapsible subagent calls)
- [ ] Handoff chain works — buttons appear and switch to the next agent
- [ ] You can explain when to use subagents (autonomous, parallel) vs. handoffs (sequential, user-reviewed)
- [ ] *(Extra)* Thorough Reviewer runs 4 subagents in parallel with different models matched to each task's complexity
