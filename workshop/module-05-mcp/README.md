# Module 5 — "Connected Intelligence"
## MCP Servers  ·  50 min  ·  IDE

---

## Learning Objectives

By the end of this module you will:

- Understand what **MCP (Model Context Protocol)** is and why it matters.
- Configure a **SQLite MCP server** and use it for data-aware development.
- Experience how MCP transforms Copilot from a code-only tool into one that understands your live data.
- Use MCP tools within your custom agents from earlier modules.

---

## 📚 Teachable Moment — What Is MCP?

Without MCP, Copilot can only work with code files and the terminal. It can read your `app.py`, but it has **no idea** what's actually in your database — how many products exist, what categories you have, or whether a query you're writing will match any real data.

**MCP (Model Context Protocol)** is an [open standard](https://modelcontextprotocol.io/) that connects AI models to external tools and data sources. Think of MCP servers as **plugins** that give the AI new capabilities.

When you connect a SQLite MCP server, Copilot can:
- Query your actual database tables
- Inspect the real schema (not just the CREATE TABLE in `schema.sql`)
- Base its code generation on actual data patterns
- Verify that a query it writes returns the expected results

This is the difference between Copilot *guessing* what your data looks like and Copilot *knowing*.

### How MCP Works

```
You (in chat) → Copilot → MCP Server → External System (DB, API, etc.)
                    ↑                          |
                    └──── results ──────────────┘
```

1. You ask Copilot something that requires external data
2. Copilot recognizes it has an MCP tool available (e.g., `query_database`)
3. Copilot calls the MCP server with the appropriate parameters
4. The server executes the action and returns results
5. Copilot incorporates the results into its response

MCP servers run locally on your machine (or remotely via streamable HTTP). They're configured in `.vscode/mcp.json`.

> **📖 Read more:** [MCP servers in VS Code](https://code.visualstudio.com/docs/copilot/customization/mcp-servers) · [Model Context Protocol](https://modelcontextprotocol.io/)

---

## Exercise 1 — Configure the SQLite MCP Server

### Goal
Connect Copilot to your app's live database so it can query real data.

### Prerequisites

You need `uvx` (the UV tool runner) installed. Verify:

```bash
uvx --version
```

If not installed, install UV first:

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

You also need the app's database to exist. If you haven't run the app yet:

```bash
python app.py &    # starts the app and creates instance/workshop.db
kill %1            # stop it — we just needed the DB created
```

### Steps

1. **Ask Copilot to configure the MCP server.** In Agent Mode, ask:

   > "Help me configure an MCP server that connects to the SQLite database at `instance/workshop.db` in this project. I want to be able to query tables and see schema from chat."

   Copilot will create or update `.vscode/mcp.json`.

2. **Verify the configuration.** Your `.vscode/mcp.json` should look like this:

   ```json
   {
     "servers": {
       "sqlite": {
         "command": "uvx",
         "args": [
           "mcp-server-sqlite",
           "--db-path",
           "${workspaceFolder}/instance/workshop.db"
         ]
       }
     }
   }
   ```

   > **⚠️ Common pitfall:** Copilot may suggest an npm-based server (`npx @modelcontextprotocol/server-sqlite`) — that package doesn't exist. The correct server is the Python package `mcp-server-sqlite`, run via `uvx`.

3. **Start the MCP server.** After saving `mcp.json`, VS Code should detect the server automatically. You may need to reload the window (`Ctrl+Shift+P` → "Developer: Reload Window"). Look for the MCP server status in the bottom status bar or via the Command Palette → "MCP: List Servers".

4. **Test the connection.** In Agent Mode, ask:

   > "What tables exist in our database? Show me the schema for each."

   You should see Copilot call the MCP `read_query` tool and return the actual table definitions from your running database — not from `schema.sql`, but from the live SQLite file.

---

## Exercise 2 — Data-Aware Development

### Goal
Use MCP to write code that's informed by actual data, not assumptions.

### Steps

1. **Explore the data.** Ask Copilot these questions and observe it querying the database:

   > "How many products do we have in each category? Show me a breakdown."

   > "Show me all pending orders with their product names and total cost."

   > "What's the most expensive product? What's the cheapest?"

   Notice: Copilot runs actual SQL queries via MCP and reports real numbers from your seeded data.

2. **Build a feature using live data.** Ask:

   > "Looking at the actual data in the products table, add a `/api/stats` endpoint that returns: total number of products, average price, total units in stock, and a breakdown of product count per category. Make sure the SQL queries work with our actual data."

   Watch Copilot:
   - First query the database to understand the data shape
   - Then write the route with SQL it has already validated against real data
   - This is fundamentally better than writing SQL blindly and hoping it works

3. **Verify.** Run any tests Copilot generated, and also test manually:

   ```bash
   curl http://localhost:5000/api/stats | python -m json.tool
   ```

4. **Data-driven test generation.** Ask:

   > "Query the database for the current product data, then write a test for the /api/stats endpoint that asserts against the actual expected values from the seed data."

   This demonstrates MCP's power for testing: the generated test will assert on real values (e.g., `assert data["total_products"] == 8`) rather than arbitrary placeholders.

---

## Exercise 3 — MCP + Custom Agents

### Goal
See how MCP tools become even more powerful when combined with the custom agents you built in Module 4.

### Steps

1. **Try using the Feature Builder agent** (from Module 4) with MCP available. Switch to the Feature Builder agent and ask:

   > "Add a `/api/products/low-stock` endpoint that returns products with stock below 30. Check the actual database first to verify which products would be returned."

   Observe: the coordinator's Research subagent can now use MCP to inspect real data as part of its analysis — it doesn't just read code patterns, it understands the actual data.

2. **Reflect on the combination.** MCP + agents means:
   - Agents can validate their own work against real data
   - Test assertions can be based on actual database state
   - The Research subagent can report real statistics, not guesses

---

## 📚 Deep Dive — MCP Ecosystem

### Server Types

MCP servers can connect to almost anything:

| Server | What it connects to |
|--------|-------------------|
| `mcp-server-sqlite` | SQLite databases |
| `mcp-server-postgres` | PostgreSQL databases |
| `mcp-server-fetch` | Web pages and APIs |
| `mcp-server-filesystem` | File system with controlled access |
| GitHub MCP (remote) | GitHub API (issues, PRs, code search) |

You'll configure the GitHub MCP server in **Module 7** when you work with the Copilot Coding Agent — that's where interacting with GitHub issues and PRs has a natural purpose.

### Local vs. Remote MCP Servers

- **Local (stdio):** Server runs on your machine via a command (like `uvx mcp-server-sqlite`). This is what you configured in Exercise 1.
- **Remote (streamable HTTP):** Server runs elsewhere, accessed via URL. GitHub's MCP server uses this model — no Docker or local process needed.

### Security

MCP servers have access to whatever they connect to. Review what each server can do:
- A SQLite MCP server can read and write your database
- A filesystem MCP server can read files you specify
- Always audit MCP server configurations, especially in shared repos

### Community MCP Servers

Browse [modelcontextprotocol.io/servers](https://modelcontextprotocol.io/) for the registry of available MCP servers. The [awesome-copilot](https://github.com/github/awesome-copilot) Tools section also lists MCP servers commonly used with Copilot.

> **📖 Read more:** [MCP servers in VS Code](https://code.visualstudio.com/docs/copilot/customization/mcp-servers) · [MCP specification](https://modelcontextprotocol.io/)

---

## Checkpoint

Before moving to Module 6, confirm:

- [ ] SQLite MCP server is configured in `.vscode/mcp.json` and running
- [ ] Copilot can query your live database and return real data
- [ ] You built the `/api/stats` endpoint using data-aware development
- [ ] You understand how MCP tools compose with custom agents
- [ ] You can explain what MCP is: an open standard that connects AI to external tools via a standardized protocol
