# 📋 Prerequisites

Welcome to the GitHub Copilot Deep-Dive Workshop! Complete this checklist before the session to ensure a smooth experience.

## Quick Start Checklist

- [ ] Python 3.11+ installed
- [ ] VS Code with GitHub Copilot extension
- [ ] GitHub Copilot Business or Enterprise license
- [ ] Git configured with your GitHub account
- [ ] GitHub Copilot CLI installed
- [ ] Workshop repository cloned and running

---

## 1. Python Environment

Verify Python 3.11 or later is available:

```bash
python3 --version
```

### Installation

**macOS** (Homebrew):
```bash
brew install python@3.12
```

**Ubuntu/Debian**:
```bash
sudo apt update && sudo apt install python3.12 python3.12-venv
```

**Windows**: Download from [python.org](https://www.python.org/downloads/) (check "Add to PATH" during install).

---

## 2. VS Code & GitHub Copilot Extension

1. Install [VS Code](https://code.visualstudio.com/) if not already installed.
2. Open Extensions (`Ctrl+Shift+X` / `Cmd+Shift+X`), search for **GitHub Copilot**, and install.
3. Sign in to your GitHub account when prompted.
4. Verify: the Copilot icon appears in the VS Code status bar.

> You need a **GitHub Copilot Business** or **Enterprise** license. Some modules (7–8) require Enterprise features like Copilot Coding Agent and Spaces. If on a Free/Individual plan, you can still complete Modules 1–6.

---

## 3. GitHub Copilot CLI

Install the CLI to use Copilot in your terminal:

```bash
npm install -g @github/copilot
```

Launch and authenticate:

```bash
copilot --banner
```

If prompted, use the `/login` command and follow the browser-based auth flow.

> **Tip:** Run `copilot` from your project directory for best context awareness.

---

## 4. Install uv (Python Tool Runner)

Module 5 uses an MCP server to connect Copilot to a SQLite database. The server runs via `uvx`, which is part of the `uv` package manager.

**macOS / Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell):**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Verify the installation:
```bash
uvx --version
```

> **Note:** You may need to restart your terminal after installing for the `uvx` command to be available.

---

## 5. Clone & Run the Workshop App

```bash
git clone <your-fork-url> github-copilot-workshop
cd github-copilot-workshop

python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

pip install -r requirements.txt
python app.py
```

Open `http://localhost:5000` — you should see the workshop homepage.

Run the test suite to confirm the data layer is working:

```bash
python -m pytest test_app.py -v
```

All 15 tests should pass.

---

## 6. Verify VS Code Settings

Open the workshop folder in VS Code. Confirm:

- Copilot Chat opens with `Ctrl+Shift+I` / `Cmd+Shift+I`
- Agent mode is available in the chat mode selector
- The `/init` command is available when you type `/` in chat

---

## Need Help?

- [GitHub Copilot docs](https://docs.github.com/en/copilot)
- [VS Code Copilot docs](https://code.visualstudio.com/docs/copilot/overview)
- Contact your workshop facilitator
