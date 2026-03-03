# Architecture

## Goal

Optimize for high-velocity AI learning loops:

1. small change
2. immediate execution
3. measurable output
4. structured reflection

## Components

- **Notebook UI (`marimo`)**
  - controls prompts, model settings, and execution actions

- **LLM runtime (`pydantic_ai.Agent`)**
  - sync loop: `run_sync`
  - stream loop: `run_stream_sync` + `stream_text(delta=True)`

- **Validation layer (`pydantic`)**
  - strict models for link inventory and routing decisions
  - catches invalid slug/url outputs early

- **Mini-project domain**
  - Instagram link routing
  - maps campaign intent to best slug

## Why this design

- keeps feedback loops fast
- makes errors observable
- makes AI output inspectable and typed
- turns prompt engineering into disciplined engineering practice
