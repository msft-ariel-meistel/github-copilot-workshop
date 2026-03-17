---
name: 'Python Standards'
description: 'Python coding conventions for the Flask workshop application'
applyTo: '**/*.py'
---

# Python Coding Standards

- Follow PEP 8 for naming, spacing, and structure.
- Use type hints for all function signatures, including return types.
- Write docstrings for all public functions using triple-quote format. Include a brief description, parameter descriptions for non-obvious params, and return type.
- Use f-strings over `.format()` or `%` formatting — they are more readable and performant.
- Use `with` statements for resource management (file handles, database connections). If `with` is not available (e.g., sqlite3 connections in Flask), use `try/finally`.
- Prefer list comprehensions over `map()`/`filter()` for simple transformations.
- Import standard library modules first, then third-party, then local — separated by blank lines.
- Use `pathlib.Path` over `os.path` for file path operations.
- Avoid bare `except:` — always catch specific exception types.
