# Implementation Plan: AgentBook CLI Tool

**Branch**: `001-agentbook-cli` | **Date**: 2026-06-08 | **Spec**: specs/001-agentbook-cli/spec.md

**Input**: Feature specification from `specs/001-agentbook-cli/spec.md`

## Summary

Build an `agentbook` CLI tool (like `ansible-playbook`) that reads a `flows.yaml` playbook, renders it through Jinja2,
and generates a valid CrewAI Flow Python class. Supports `run` (generate + execute) and `generate` (output only) commands.

The tool eliminates the need for users to write CrewAI boilerplate Python code for workflow orchestration —
they define agents in `agents.yaml`, tasks in `tasks.yaml`, and the workflow structure in `flows.yaml`.

## Technical Context

**Language/Version**: Python 3.10+

**Primary Dependencies**: `crewai>=1.14.0`, `jinja2`, `pyyaml`, `click` (CLI framework)

**Storage**: Files — reads `flows.yaml` from disk, writes generated `.py` to stdout or file

**Testing**: pytest with `pytest-click` for CLI tests, fixtures for sample `flows.yaml` files

**Target Platform**: Cross-platform CLI (Linux, macOS, Windows)

**Project Type**: CLI tool (code generator + CrewAI wrapper)

**Performance Goals**: Convert a 10-task flows.yaml in under 3 seconds; `run` command end-to-end in same time as raw CrewAI execution

**Constraints**: No CrewAI import needed for `generate` mode (works offline); `run` mode requires `crewai` installed

**Scale/Scope**: Single-file YAML input (`flows.yaml`), single-file Python output by default; supports `--output` flag for custom destination

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Result: PASS**

All 6 principles apply and are satisfied:

| Principle | Alignment |
|-----------|-----------|
| I. YAML-First Playbooks | `flows.yaml` IS the playbook — no additional DSL introduced |
| II. Agent Decoupling | Agents referenced by identifier string, defined in separate `agents.yaml` |
| III. Jinja2 Templating | Default Jinja2 template ships with tool; `--template` flag for custom |
| IV. Declarative Semantics | `flows.yaml` describes what, not how — CLI handles CrewAPI wiring |
| V. Sequential Default | `mode: sequential` is default; parallel is opt-in via flows.yaml |
| VI. Output Validation | Guardrails not required for MVP; can be added via params passthrough |

**Technical Constraints**: All satisfied — Python 3.10+, no code execution in playbooks, checkpointing compatible.

**No complexity justification needed** — feature scope is proportional to the problem.

## Project Structure

### Documentation (this feature)

```text
specs/001-agentbook-cli/
├── spec.md               # Feature specification
├── plan.md               # This file
├── research.md           # Phase 0: CrewAI Flow API patterns
├── data-model.md         # Phase 1: flows.yaml schema + entities
├── contracts/            # Phase 1: CLI interface and YAML schema
├── quickstart.md         # Phase 1: Getting started guide
└── tasks.md              # Phase 2: Task breakdown (created by /speckit.tasks)
```

### Source Code (repository root)

```text
src/agentbook/
├── cli/
│   ├── __init__.py
│   ├── main.py           # Click CLI entrypoint (run, generate)
│   └── commands/
│       ├── __init__.py
│       ├── run.py        # generate + execute
│       └── generate.py   # code generation only
├── core/
│   ├── __init__.py
│   ├── flow.py           # Flow dataclass (parsed from YAML)
│   ├── task.py           # Task dataclass
│   ├── parser.py         # YAML parser + Jinja2 renderer
│   ├── validator.py      # Schema validation
│   └── generator.py      # Jinja2 -> CrewAI Flow code generation
├── templates/
│   ├── default.j2        # Default CrewAI Flow generation template
│   └── __init__.py
└── __init__.py

tests/
├── fixtures/
│   ├── simple_flow.yaml
│   ├── invalid_flow.yaml
│   └── custom_template.j2
├── test_parser.py
├── test_generator.py
├── test_validator.py
└── test_cli.py
```

**Structure Decision**: Single Python package (`agentbook`) with separate `cli/`, `core/`, and `templates/` modules. Tests mirror the source structure. This keeps the codebase simple while maintaining separation of concerns between parsing, generation, and CLI handling.

## Complexity Tracking

No constitution violations — Complexity Tracking section not required.
