# Implementation Plan: LLM YAML to Python Converter

**Branch**: `002-llms-yaml-convert` | **Date**: 2026-06-08 | **Spec**: specs/002-llms-yaml-convert/spec.md

**Input**: Feature specification from `/specs/002-llms-yaml-convert/spec.md`

## Summary

Add `agentbook llm` CLI command that reads `config/llms.yaml` and generates a Python file with CrewAI `LLM()` instances. Follows the same parse → validate → generate pipeline as the existing `run`/`generate` commands for `flows.yaml`, reusing PyYAML, Jinja2, and Click infrastructure.

## Technical Context

**Language/Version**: Python 3.10+

**Primary Dependencies**: `crewai>=1.14.0` (for LLM class), `jinja2`, `pyyaml`, `click` (all existing)

**Storage**: N/A — pure code generation, no persistence

**Testing**: `pytest` (test patterns to follow when tests are added)

**Target Platform**: Linux/macOS/WSL CLI

**Project Type**: CLI tool (existing agentbook package)

**Performance Goals**: N/A — single-file generation completes under 1 second

**Constraints**: Must mirror existing parse → validate → generate → output pipeline pattern; must not break existing `run`/`generate` commands

**Scale/Scope**: Single new CLI command, one new Jinja2 template, one new data model

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Gate | Status | Rationale |
|------|--------|-----------|
| **I. YAML-First** | ✅ PASS | LLMs are defined in YAML (`config/llms.yaml`) — no new DSL |
| **II. Agent Decoupling** | ✅ PASS | LLM config is separate from agent definitions; maps to CrewAI's `LLM()` constructor |
| **III. Jinja2 Templating** | ✅ PASS | Uses existing Jinja2 pipeline for code generation |
| **IV. Declarative Semantics** | ✅ PASS | User declares LLM config in YAML; no Python code required |
| **V. Sequential Default** | ✅ N/A | Not a workflow — config conversion only, no execution ordering |
| **VI. Output Validation** | ✅ PASS | `ast.parse()` validates generated Python before output (reuses existing pattern) |
| **Technical: no build step** | ✅ PASS | YAML → Python generation is compile-time only, not a build |
| **Technical: no code exec** | ✅ PASS | Generated code is written to file/stdout, not executed |
| **Technical: no new deps** | ✅ PASS | Reuses existing `pyyaml`, `jinja2`, `click`, `ast` |

**No violations** — feature is low complexity and fits within existing architectural patterns.

## Project Structure

### Documentation (this feature)

```text
specs/002-llms-yaml-convert/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (not applicable — no API)
└── tasks.md             # Generated later by /speckit.tasks
```

### Source Code (repository root)

```text
src/agentbook/
├── core/
│   ├── llm_config.py          # NEW — LLMConfig dataclass
│   ├── llm_parser.py          # NEW — config/llms.yaml parser
│   ├── llm_validator.py       # NEW — LLM config validation
│   └── generator.py           # MODIFY — add support for LLM template rendering
├── cli/
│   └── commands/
│       └── llm.py             # NEW — `agentbook llm` command
├── templates/
│   ├── default.j2             # existing (unchanged)
│   └── llm_default.j2         # NEW — Jinja2 template for LLM Python output
└── cli/main.py                # MODIFY — register llm command

tests/
└── test_llm_converter.py      # NEW — tests for llm parser/validator/generator
```

**Structure Decision**: Follows existing codebase patterns exactly — each logical concern gets its own module under `core/`, a CLI command under `cli/commands/`, and a template under `templates/` — consistent with how `flow.py` + `parser.py` + `validator.py` + `generator.py` + `run.py` + `generate.py` + `default.j2` are organized.

## Complexity Tracking

> **No violations — Constitution Check passed without justification needed.**
