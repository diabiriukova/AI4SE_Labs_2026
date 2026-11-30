# AGENTS.md

## Project purpose

This repository contains coursework for AI4SE Labs 2026. It combines Markdown assignments and reports with small Python experiments covering prompting, requirements engineering, software design, implementation, retrieval-augmented generation, and prompt/skill analysis.

## Repository map

- `Assessments/` - lecturer or model assessments.
- `Week_03_Prompting/` - prompt exercises, datasets, metric scripts, and reports.
- `Week_04_Requirements/Task_1/` - requirements extraction agent, source corpus, and generated reports.
- `Week_05_Designing/` - architecture decisions and design reports.
- `Week_06_Implementation/AI4SE_Playground/` - nested Git sample repository and Python playground package.
- `Week_06_Implementation/Assignments/Task_1..6/` - repository analysis, chunking, embeddings, retrieval, code generation, and bonus tasks.
- `Week_08_Dissecting/` - system prompt and skill analysis assignments.

Each task normally contains a `Task_*.md` specification and a corresponding report or script. Preserve this assignment/report structure unless a task explicitly requires otherwise.

## Technologies and dependencies

- Python 3; examples use type hints, `dataclasses`, `pathlib`, `argparse`, and `ast`.
- OpenAI API integration uses `openai`, `python-dotenv`, and model configuration through environment variables.
- LangGraph/LangChain are used for the requirements agent: `langgraph`, `langchain-openai`.
- Retrieval tasks use `sentence-transformers`, `chromadb`, and a persistent Chroma database.
- Tests use `pytest`.
- There is no root package manifest or unified build system. Task dependencies are installed locally into `.venv`/`.venv312` environments, and virtual environments must not be committed.
- API secrets belong in ignored `.env` files; never hard-code or commit credentials.

## Architecture

- `Week_04_Requirements/Task_1/agentic_network.py` implements a deterministic LangGraph workflow: load documents, extract requirements, merge duplicates, validate structure, review quality, refine if needed, and render JSON/Markdown.
- `Week_06_Implementation/Assignments/Task_2` chunks repository text with overlap.
- `Task_3` creates 384-dimensional `all-MiniLM-L6-v2` embeddings in a persistent Chroma collection named `repository_chunks`.
- `Task_4` retrieves matching chunks for natural-language queries.
- `Task_5` retrieves context, prompts an allowed LLM model, validates generated Python AST, and optionally applies one method replacement with a backup.
- `AI4SE_Playground/playground/` is a separate small Python library for tests and implementation exercises; `tests/` contains pytest coverage.

## Coding conventions

- Prefer clear, readable, maintainable code and short explanations only for non-obvious decisions.
- Use Python 3 syntax, `from __future__ import annotations`, type hints, and descriptive names.
- Use `pathlib.Path` for filesystem operations and `argparse.ArgumentParser` for CLI entry points.
- Keep scripts executable via `if __name__ == "__main__": main()`.
- Preserve existing public function signatures and task output formats unless the assignment explicitly changes them.
- Validate external and JSON input, raise meaningful errors, and do not print credentials or secrets.
- For retrieval/output scripts, keep default paths and generated artifacts specific to their Task directory. Do not silently replace source files; prefer backups and explicit flags.
- Add focused pytest tests for behavior changes; avoid generated caches and virtual environments.

## Validation

Run the smallest relevant check:

- Playground/package tests: `cd Week_06_Implementation/AI4SE_Playground/playground && pytest`
- Standalone Python scripts: run their `--help` or the Task-specific command documented in the nearby `Task_*.md`/report.
- Syntax-only check when no test exists: `python3 -m compileall <changed-python-directory>`

Do not use `compileall` or pytest to replace task-specific required reports or generated outputs.
