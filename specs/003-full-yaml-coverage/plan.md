# Implementation Plan: Full YAML Coverage for CrewAI

**Branch**: `003-full-yaml-coverage` | **Date**: 2026-06-08 | **Spec**: specs/003-full-yaml-coverage/spec.md

**Input**: Feature specification from specs/003-full-yaml-coverage/spec.md

## Summary

Add three new `agentbook` subcommands (`agents`, `tasks`, `setup`) that convert CrewAI `config/agents.yaml`, `config/tasks.yaml`, and `crew.yaml` to native Python code. Reuses the existing parse → validate → generate → output pipeline established by `agentbook run`/`generate`/`llm`. Each command maps YAML keys to CrewAI Python constructor arguments (`Agent()`, `Task()`, `@CrewBase` class) using dedicated Jinja2 templates.

## Technical Context

**Language/Version**: Python 3.10+

**Primary Dependencies**: `crewai>=1.14.0` (for Agent, Task, CrewBase classes), `jinja2`, `pyyaml`, `click` (all existing)

**Storage**: N/A — pure code generation, no persistence

**Testing**: `pytest` (test patterns to follow when tests are added)

**Target Platform**: Linux/macOS/WSL CLI

**Project Type**: CLI tool (existing agentbook package)

**Performance Goals**: N/A — single-file generation completes under 2 seconds per file

**Constraints**: Must follow existing parse → validate → generate → output pipeline; YAML field names must match CrewAI constructor parameter names for 1:1 mapping; must not break existing `run`/`generate`/`llm` commands

**Scale/Scope**: Three new CLI commands (`agents`, `tasks`, `setup`), three new Jinja2 templates, two new data models (`AgentConfig`, `TaskConfig`), one orchestration parser (`crew.yaml`)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Gate | Status | Rationale |
|------|--------|-----------|
| **I. YAML-First** | ✅ PASS | Agents, tasks, and crew are all defined in YAML — no new DSL |
| **II. Agent Decoupling** | ✅ PASS | Agent YAML config is separate from playbooks; maps to CrewAI `Agent()` constructor |
| **III. Jinja2 Templating** | ✅ PASS | Uses existing Jinja2 pipeline for code generation from bundled templates |
| **IV. Declarative Semantics** | ✅ PASS | User declares agents/tasks in YAML; no Python code required in the YAML |
| **V. Sequential Default** | ✅ N/A | Config conversion only, not execution ordering |
| **VI. Output Validation** | ✅ PASS | `ast.parse()` validates generated Python before output (reuses existing pattern) |
| **Technical: no build step** | ✅ PASS | YAML → Python generation is compile-time only, not a build |
| **Technical: no code exec** | ✅ PASS | Generated code is written to file/stdout, never executed |
| **Technical: no new deps** | ✅ PASS | Reuses existing `pyyaml`, `jinja2`, `click` |

**No violations** — feature extends existing patterns without introducing new framework layers or dependencies.

## Project Structure

### Documentation (this feature)

```text
specs/003-full-yaml-coverage/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Not applicable — CLI tool, no API
└── tasks.md             # Generated later by /speckit.tasks
```

### Source Code (repository root)

```text
src/agentbook/
├── core/
│   ├── agent_config.py          # NEW — AgentConfig dataclass
│   ├── agent_parser.py          # NEW — config/agents.yaml parser
│   ├── agent_validator.py       # NEW — agent config validation
│   ├── task_config.py           # NEW — TaskConfig dataclass
│   ├── task_parser.py           # NEW — config/tasks.yaml parser
│   ├── task_validator.py        # NEW — task config validation
│   ├── crew_parser.py           # NEW — crew.yaml parser
│   ├── crew_validator.py        # NEW — crew config validation
│   ├── llm_config.py            # existing (unchanged)
│   ├── llm_parser.py            # existing (unchanged)
│   ├── llm_validator.py         # existing (unchanged)
│   └── generator.py             # MODIFY — add dispatch for agent/task/crew
├── cli/
│   ├── commands/
│   │   ├── agents.py            # NEW — `agentbook agents` command
│   │   ├── tasks.py             # NEW — `agentbook tasks` command
│   │   └── setup.py             # NEW — `agentbook setup` command
│   └── main.py                  # MODIFY — register new commands
├── templates/
│   ├── agent_default.j2         # NEW — Jinja2 template for Agent Python output
│   ├── task_default.j2          # NEW — Jinja2 template for Task Python output
│   └── crew_default.j2          # NEW — Jinja2 template for CrewBase Python output
└── models/
    └── tool_strings.py          # OPTIONAL — tool name to import mapping

tests/
└── test_yaml_converter.py       # NEW — tests for agent/task/crew conversion
```

## Complexity Tracking

> **No violations — Constitution Check passed without justification needed.**
