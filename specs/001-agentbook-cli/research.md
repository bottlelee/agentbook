# Research: CrewAI Flow API Patterns for Code Generation

## Decision: Use CrewAI Flow as the Target Generation Format

The `agentbook` CLI generates a CrewAI Flow class — not a raw Crew. This aligns with
CrewAI's recommendation of Flows as the "production architecture" and gives users
the most natural entry point.

## Key Findings

### Flow Structure (from docs.crewai.com, verified 2026-06)

- **Entry point**: A class inheriting from `Flow[StateModel]` where `StateModel` is
  a Pydantic `BaseModel` (structured) or used as a dict (unstructured).
- **Decorators**: `@start()` marks the first method(s); `@listen(method)` chains
  subsequent methods. `@router(method)` enables conditional branching.
- **State**: `self.state` holds all data passed between steps. Can be a `dict`
  (unstructured) or `BaseModel` (structured).
- **Crews vs inline**: A flow method can either call `crew.kickoff()` for complex
  multi-agent work or use direct `llm.call()` for simple tasks.

### AgentBook Template Requirements

The default Jinja2 template must produce:

1. A valid `Flow[dict]` class (unstructured state = simpler template)
2. Each task from flows.yaml becomes a `@start()` or `@listen()` method
3. The method reads `src` file (if present), passes `prompt` to agent/crew,
   writes result to `dest` file (if present)
4. Sequential tasks use `@start()` → `@listen()` → `@listen()` chaining

### Alternatives Considered

1. **Raw Crew generation** — Rejected: Crews don't have state management or
   event-driven flow between tasks. Forces user into Python for anything complex.
2. **Direct CrewAI task list** — Rejected: Loses the structured execution model
   that makes Flows valuable.
3. **LangChain LCEL** — Rejected: Not aligned with CrewAI-first design choice.

## Template Design Decision

The default template will generate a Flow using unstructured state (`dict`), keeping
the generated code minimal. Each task gets one method. Tasks are chained via
`@start()` for the first task and `@listen(prev_method)` for subsequent ones.

Files (`src`/`dest`) are handled within each method using standard Python I/O.
The agent call goes through `crew.kickoff()` with a single-agent Crew.

## Dependency Justification

| Dependency | Purpose | Verified |
|------------|---------|----------|
| `crewai>=1.14.0` | Flow runtime, Agent/Task/Crew classes | Docs confirm Flow API stable since v1.8+ |
| `jinja2` | Template engine for code generation | Included since initial design |
| `pyyaml` | Parse flows.yaml | Standard YAML library |
| `click` | CLI framework (argparse alternative) | Industry standard for Python CLI tools |
