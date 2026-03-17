# Reference Solutions

Reference implementations for each module's exercises — for **facilitators** and **self-service learners** to compare against.

**Do not copy-paste these files during the workshop.** Participants use Copilot's `/create-*` commands and natural language to generate their own versions. These show one possible good outcome.

## Structure

```
solutions/
├── module-01/                                   # Custom Instructions
│   ├── copilot-instructions.md                  # Repo-wide project context
│   └── instructions/
│       └── python.instructions.md               # Python rules (applyTo: **/*.py)
├── module-02/prompts/                           # Prompt Files & Vision
│   ├── add-route.prompt.md                      # Route scaffolding
│   ├── code-review.prompt.md                    # DRY analysis
│   └── handoff.prompt.md                        # Context transfer
├── module-03/skills/flask-feature/              # Agent Skills
│   └── SKILL.md                                 # Feature scaffolding skill
├── module-04/agents/                            # Agent Orchestration
│   ├── feature-builder.agent.md                 # Coordinator (Ex. A)
│   ├── research.agent.md                        # Worker subagent
│   ├── plan.agent.md                            # Worker subagent
│   ├── code-analyzer.agent.md                   # Handoff chain (Ex. B)
│   ├── fix-agent.agent.md                       # Handoff chain
│   ├── verify-agent.agent.md                    # Handoff chain
│   ├── thorough-reviewer.agent.md               # Multi-perspective (Ex. C)
│   ├── security-reviewer.agent.md               # Deep reasoning model
│   ├── correctness-reviewer.agent.md            # Deep reasoning model
│   ├── code-quality-reviewer.agent.md           # Fast model
│   └── architecture-reviewer.agent.md           # General-purpose model
└── module-06/                                   # Testing & Quality
    ├── skills/flask-testing/SKILL.md            # Pytest patterns skill
    ├── agents/coverage-engineer.agent.md        # Coverage loop agent
    └── hooks/post-edit-format.sh                # Auto-format hook
```

Modules 5 and 7 involve configuration and cloud workflows — no standalone solution files.
