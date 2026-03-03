# PydanticAI Fast Loop Lab

A dedicated GitHub-ready project for learning AI programming by implementation.

This lab centers on one skill: building the **fastest prompt iteration loop** with PydanticAI,
then applying it to a practical mini-project: an **Instagram link router / custom short-link chooser**.

## What You Get

- `marimo` notebook with an editable **run-measure-iterate** loop
- sync + streaming execution paths
- latency and output metrics
- structured output validation using Pydantic
- mini-project for `.bit.ly`-style link routing logic
- GitHub community standards (`.github` templates + health docs + CI)

## Quick Start

### 1) Install dependencies (fixes "marimo not installed")

```bash
uv sync
```

If you prefer pip:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e .
```

### 2) Set API key

Use your preferred provider key (for default model string `openai:gpt-4o-mini`):

```bash
export OPENAI_API_KEY="your_key_here"
```

### 3) Launch the notebook

```bash
uv run marimo edit notebooks/pydantic_ai_fast_loop_lab.py
```

## Notebook Tracks

1. **Track A: Fast Prompt Loop**
- edit system/user prompts
- run a single call
- inspect latency + output
- repeat quickly

2. **Track A2: Streaming Loop**
- run `run_stream_sync`
- inspect chunk behavior
- track time-to-first-token

3. **Track B: Instagram Link Router**
- parse/validate link inventory JSON
- generate structured routing decision
- enforce slug validity and inventory membership
- preview redirect URL

## Curry-Howard Proof Code

You asked for \"code is proof\" directly in this repo. Added:

- [proofs/curry_howard.py](proofs/curry_howard.py)
- [tests/test_curry_howard.py](tests/test_curry_howard.py)
- [docs/CURRY_HOWARD.md](docs/CURRY_HOWARD.md)

Run the proof tests:

```bash
.venv/bin/pytest tests/test_curry_howard.py
```

## Project Structure

```text
pydantic-ai-fast-loop-lab/
  notebooks/
    pydantic_ai_fast_loop_lab.py
  docs/
    ARCHITECTURE.md
    LEARNING_WORKFLOW.md
  tests/
    test_router_models.py
  .github/
    ISSUE_TEMPLATE/
    workflows/
    PULL_REQUEST_TEMPLATE.md
    dependabot.yml
  pyproject.toml
```

## GitHub Standards Included

This repository follows your shared `.github` baseline:

- `CODE_OF_CONDUCT.md`
- `CONTRIBUTING.md`
- `SECURITY.md`
- `SUPPORT.md`
- issue templates
- PR template
- Dependabot config
- Python CI workflow

## Create Dedicated Private GitHub Repo

After `git init` and first commit:

```bash
gh repo create pydantic-ai-fast-loop-lab --private --source=. --remote=origin --push
```

If your preferred remote name or org differs:

```bash
gh repo create <org-or-user>/pydantic-ai-fast-loop-lab --private --source=. --remote=origin --push
```

## Development Commands

```bash
uv run ruff check .
uv run pytest
uv run python -m py_compile notebooks/pydantic_ai_fast_loop_lab.py
```
