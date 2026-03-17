# GitHub Copilot Deep-Dive Workshop

A full-day, hands-on workshop for anyone who wants to master GitHub Copilot's advanced capabilities — not just use autocomplete, but build production-grade AI-assisted development workflows.

---

## What This Workshop Is

You'll spend a full day building and extending a real application while learning every layer of GitHub Copilot's customization stack. By the end, you'll have created custom instructions, reusable prompts, agent skills, multi-agent orchestration systems, MCP integrations, and automated testing workflows — all hands-on, all from scratch.

**This is not a "paste this prompt and watch" workshop.** You'll use Copilot's built-in generation commands (`/init`, `/create-prompt`, `/create-skill`, `/create-agent`, `/create-hook`) to craft every configuration file yourself. The workshop guides you on *what to ask for* and *why*, not what to copy.

### Who This Is For

Anyone who wants to learn GitHub Copilot capabilities in a hands-on way — developers, tech leads, platform engineers, or anyone curious about AI-assisted development.

You don't need to be a Python developer or web developer. The application is intentionally simple — the focus is on Copilot, not on Flask.

### What You'll Need

- VS Code with the GitHub Copilot extension
- GitHub Copilot Business or Enterprise license
- Python 3.11+ installed
- Git configured with your GitHub account

Full setup instructions: [Prerequisites](workshop/prerequisite.md)

---

## The Application: DevSupply

The workshop uses **DevSupply** — a small developer equipment shop — as the vehicle for all exercises. You'll extend this app throughout the day using Copilot's capabilities.

### What's in the app right now

**3 web pages** that render data from the database:
- `/` — Homepage showing featured products with images, prices, and stock levels
- `/orders` — Recent orders table with product names, quantities, and status
- `/about` — Shop description and API documentation

**5 REST API endpoints:**
- `GET /api/products` — List all products (filter by `?category=`)
- `POST /api/products` — Create a product (validates required fields)
- `GET /api/products/<id>` — Get a single product
- `GET /api/orders` — List all orders (filter by `?status=`)
- `POST /api/orders` — Place an order (checks stock, decrements inventory)

**2 database tables** (SQLite, auto-seeded on startup):
- `products` — 8 items across Electronics, Accessories, and Furniture (keyboards, mice, hubs, stands, etc.)
- `orders` — 5 sample orders in various statuses (pending, confirmed, shipped, delivered)

**15 automated tests** covering all pages and API endpoints.

### How the code is organized

```
app.py          Flask routes — pages + API endpoints
database.py     SQLite connection, table creation, seed data
models.py       Product and Order dataclasses
schema.sql      Table definitions with constraints and indexes
test_app.py     pytest test suite
templates/      Jinja2 HTML templates (base, index, orders, about)
static/         CSS and product images
```

### The patterns to notice

Every API route follows the same structure. This repetition is intentional — it gives Copilot clear patterns to learn from, and gives you something consistent to extend:

```python
@app.route('/api/products', methods=['GET'])
def list_products():
    conn = get_db()
    try:
        rows = conn.execute("SELECT * FROM products ORDER BY name").fetchall()
        return jsonify([dict(r) for r in rows])
    finally:
        conn.close()
```

Key conventions: thin routes (validation + response only), parameterized SQL (`?` placeholders, never string formatting), consistent error format (`{"error": "message"}`), try/finally for database connections.

### Running it

```bash
python3 -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py                                          # → http://localhost:5000
python -m pytest test_app.py -v                        # → 15 tests should pass
```

---

## How the App Evolves During the Workshop

Each module adds both Copilot knowledge AND new features to the app:

| Module | Copilot Capability | What Happens to the App |
|--------|-------------------|------------------------|
| **1. Custom Instructions** | Configure `copilot-instructions.md` | No code changes — describe the app to Copilot, test that generated code follows your rules |
| **2. Prompts & Vision** | Create reusable `/slash-commands`, use vision | Generate a new resource (e.g., suppliers) via prompt, build a product detail page from a wireframe image |
| **3. Agent Skills** | Encode team patterns in a skill | Add another entity (e.g., categories) using the skill — consistent with existing patterns |
| **4. Agent Orchestration** | Build multi-agent systems | Feature Builder agent adds complex features; Analyze→Fix→Verify chain improves code quality |
| **5. MCP Servers** | Connect to live database | Build a `/api/stats` endpoint informed by real data; agents query actual DB |
| **6. Testing & Hooks** | Testing skill + coverage agent + hooks | Push test coverage toward 90%+; auto-format and auto-test after every edit |
| **7. Coding Agent** | Assign issues to Copilot | CCA autonomously implements a feature and opens a PR |

By the end, the app has grown from **2 tables / 5 endpoints / 15 tests** to roughly **4–5 tables / 10+ endpoints / 30+ tests** — all generated through increasingly sophisticated Copilot features.

---

## Workshop Modules

| # | Module | Duration | Focus | Link |
|---|--------|----------|-------|------|
| 0 | **Prerequisites** | Pre-work | Setup | [📋 prerequisite.md](workshop/prerequisite.md) |
| 1 | **The Copilot Customization Stack** | 45 min | Custom Instructions | [📁 module-01](workshop/module-01-custom-instructions/) |
| 2 | **Task Automation** | 45 min | Prompt Files & Vision | [📁 module-02](workshop/module-02-prompts-and-vision/) |
| 3 | **Institutional Knowledge** | 45 min | Agent Skills | [📁 module-03](workshop/module-03-agent-skills/) |
| 4 | **Agent Orchestration** | 50 min | Subagents & Handoffs | [📁 module-04](workshop/module-04-agent-orchestration/) |
| 5 | **Connected Intelligence** | 50 min | MCP Servers | [📁 module-05](workshop/module-05-mcp/) |
| 6 | **Test & Quality Engineering** | 50 min | Testing Skill, Coverage Agent & Hooks | [📁 module-06](workshop/module-06-testing-quality/) |
| 7 | **The Autonomous Engineer** | 60 min | GitHub MCP, Coding Agent & Code Review | [📁 module-07](workshop/module-07-coding-agent-code-review/) |

### Learning Arc

```
Phase 1: Foundation (Modules 1–3)          Phase 2: Advanced IDE (Modules 4–6)
─────────────────────────────────          ───────────────────────────────────
Instructions → Prompts+Vision → Skills    Agents → MCP → Testing+Hooks

Phase 3: Cloud (Module 7)
─────────────────────────
GitHub MCP + Coding Agent + Code Review
```

### What You'll Create

By the end of the workshop, your `.github/` directory will contain the full Copilot customization hierarchy:

```
.github/
├── copilot-instructions.md                    # Module 1: project facts
├── instructions/
│   └── python.instructions.md                 # Module 1: Python-specific rules
├── prompts/
│   ├── add-route.prompt.md                    # Module 2: endpoint scaffolding
│   ├── code-review.prompt.md                  # Module 2: DRY analysis
│   └── handoff.prompt.md                      # Module 2: context transfer
├── skills/
│   ├── flask-feature/SKILL.md                 # Module 3: feature scaffolding
│   └── flask-testing/SKILL.md                 # Module 6: test patterns
├── agents/
│   ├── feature-builder.agent.md               # Module 4: coordinator
│   ├── research.agent.md                      # Module 4: subagent
│   ├── plan.agent.md                          # Module 4: subagent
│   ├── code-analyzer.agent.md                 # Module 4: handoff chain
│   ├── fix-agent.agent.md                     # Module 4: handoff chain
│   ├── verify-agent.agent.md                  # Module 4: handoff chain
│   └── coverage-engineer.agent.md             # Module 6: coverage loop
└── hooks/                                     # Module 6: auto-format + auto-test
```

---

## Project Structure

```
github-copilot-workshop/
├── app.py                     # Flask routes (3 pages + 5 API endpoints)
├── database.py                # SQLite init, connection helper, seed data
├── models.py                  # Product and Order dataclasses
├── schema.sql                 # Table definitions with constraints
├── test_app.py                # 15 pytest tests
├── requirements.txt           # Flask, pytest, ruff
├── templates/                 # Jinja2 templates (base, index, orders, about)
├── static/                    # CSS + product images
├── images/                    # wireframe.png for Module 2 vision exercise
├── workshop/                  # 7 module guides (start here)
│   ├── prerequisite.md
│   ├── module-01-custom-instructions/
│   ├── module-02-prompts-and-vision/
│   ├── module-03-agent-skills/
│   ├── module-04-agent-orchestration/
│   ├── module-05-mcp/
│   ├── module-06-testing-quality/
│   └── module-07-coding-agent-code-review/
└── solutions/                 # Reference implementations (don't copy-paste)
```

---

## Resources

- [VS Code Copilot Customization](https://code.visualstudio.com/docs/copilot/copilot-customization) — official docs for instructions, prompts, skills, agents, hooks
- [Copilot Customization Concepts](https://code.visualstudio.com/docs/copilot/concepts/customization) — when to use each type
- [github/awesome-copilot](https://github.com/github/awesome-copilot) — community agents, skills, instructions, hooks
- [Agent Skills Standard](https://agentskills.io/) — open standard for portable skills
- [GitHub Copilot Docs](https://docs.github.com/en/copilot) — full documentation
- [AI Model Comparison](https://docs.github.com/en/copilot/reference/ai-models/model-comparison) — model strengths and when to use each

## License

This workshop is provided as an educational resource under the [MIT License](LICENSE).

---

## Author

Created by [Ariel Meistel](https://www.linkedin.com/in/ariel-meistel-5761ab169/), Cloud Architect at Microsoft.
