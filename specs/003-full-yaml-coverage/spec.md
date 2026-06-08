# Feature Specification: Full YAML Coverage for CrewAI

**Feature Branch**: `003-full-yaml-coverage`

**Created**: 2026-06-08

**Status**: Draft

**Input**: User description: "I want agentbook can fully driven by YAML defination. any of the crewai setup that doesn't use YAML? let agentbook read a YAML file then convert to crewai readable codes."

## User Scenarios & Testing

### User Story 1 - Convert Agents YAML to Python (Priority: P1)

A user writes a `config/agents.yaml` file (following CrewAI's standard format with role, goal, backstory, LLM, and tools for each agent), then runs `agentbook agents config/agents.yaml` to generate a Python file with CrewAI `Agent()` instances.

**Why this priority**: Agents are the fundamental building block of any CrewAI project. Without agent conversion, user cannot set up a CrewAI project entirely from YAML.

**Independent Test**: Can be fully tested by writing a 3-agent YAML file (esAgent, logAnalyzer, dataFetcher) and verifying the output is valid Python with `from crewai import Agent` and one `Agent()` per entry.

**Acceptance Scenarios**:

1. **Given** a `config/agents.yaml` defining 3 agents with role, goal, backstory, LLM reference, and tools, **When** user runs `agentbook agents config/agents.yaml`, **Then** the CLI outputs valid Python code importing `Agent` from `crewai` with one `Agent()` instance per agent
2. **Given** a `config/agents.yaml` with an agent missing a required `role` field, **When** user runs the converter, **Then** the CLI reports which field is missing with a clear error message
3. **Given** a `config/agents.yaml` where an agent references an LLM by name (e.g., `llm: fast_llm`), **When** user runs the converter, **Then** the generated code references that LLM by the corresponding constant from the generated `llms.py`

---

### User Story 2 - Convert Tasks YAML to Python (Priority: P1)

A user writes a `config/tasks.yaml` file (following CrewAI's standard format with description, expected_output, agent assignment, and output_config for each task), then runs `agentbook tasks config/tasks.yaml` to generate a Python file with CrewAI `Task()` instances.

**Why this priority**: Tasks are the second fundamental building block alongside agents. Both must be convertible for a fully YAML-driven workflow.

**Independent Test**: Can be fully tested by writing a 3-task YAML file referencing previously defined agents and verifying the output is valid Python with `from crewai import Task` and one `Task()` per entry.

**Acceptance Scenarios**:

1. **Given** a `config/tasks.yaml` defining tasks with description, expected_output, and agent assignment, **When** user runs `agentbook tasks config/tasks.yaml`, **Then** the CLI outputs valid Python code importing `Task` from `crewai` with one `Task()` instance per task
2. **Given** a `config/tasks.yaml` where a task references a non-existent agent, **When** user runs the converter, **Then** the CLI reports the unresolved agent reference

---

### User Story 3 - Orchestrate a Full Crew Setup from YAML (Priority: P2)

A user writes a single `crew.yaml` file that defines the complete crew configuration: which agents and tasks to include, which process mode (sequential/hierarchical), and optional settings (memory, verbose, cache). Running `agentbook setup crew.yaml` generates a complete `crew.py` file with a `@CrewBase` decorated class that wires everything together.

**Why this priority**: This ties agents and tasks together into a runnable unit. Without it, users still need to write Python to wire up their crew.

**Independent Test**: Can be fully tested by writing a 2-agent + 2-task crew.yaml, running the converter, and verifying the output is valid Python with `@CrewBase`, `@agent`, `@task`, and `@crew` decorators plus the proper wiring.

**Acceptance Scenarios**:

1. **Given** a `crew.yaml` defining agents and tasks by name reference, **When** user runs `agentbook setup crew.yaml`, **Then** the CLI outputs a complete `crew.py` file that imports from `crewai`, defines a class decorated with `@CrewBase`, and properly wires agents and tasks together
2. **Given** existing `config/agents.yaml` and `config/tasks.yaml` files plus a `crew.yaml` that references them, **When** user runs `agentbook setup crew.yaml --with-configs`, **Then** the CLI generates `agents.py`, `tasks.py`, and `crew.py` in one invocation

---

### Edge Cases

- A `config/agents.yaml` defines agents but the referenced LLM name doesn't match any entry from `config/llms.yaml` — CLI warns and skips the LLM reference
- Agents and tasks YAML files use CrewAI's full configuration surface (tools list, output_pydantic, context from other tasks) — converter handles all standard fields
- YAML defines circular dependencies between tasks — CLI detects and reports the cycle before generation
- Generated Python imports agents/tasks/LLMs from sibling modules — CLI supports configurable import paths

## Requirements

### Functional Requirements

- **FR-001**: CLI MUST accept a `config/agents.yaml` file and produce valid CrewAI Python code with `Agent()` instances via a dedicated `agents` command
- **FR-002**: CLI MUST accept a `config/tasks.yaml` file and produce valid CrewAI Python code with `Task()` instances via a dedicated `tasks` command
- **FR-003**: CLI MUST accept a `crew.yaml` file and produce a complete `crew.py` with `@CrewBase` wiring via a dedicated `setup` command
- **FR-004**: The `setup` command SHOULD support a `--with-configs` flag that processes agents.yaml and tasks.yaml in the same invocation
- **FR-005**: All generated Python code MUST be syntactically correct and pass syntax validation before output
- **FR-006**: Each converter command MUST support `--output` / `-o` flag to write to file, defaulting to stdout
- **FR-007**: Each converter command MUST support `--template` flag for custom Jinja2 templates
- **FR-008**: Each converter command MUST validate YAML schemas and report missing required fields with specific error messages
- **FR-009**: Converter commands MUST exit with non-zero code on any error

### Key Entities

- **Agent Config**: A YAML entry in `config/agents.yaml` defining a CrewAI agent with role, goal, backstory, optional LLM reference, and optional tools list. Maps to a `crewai.Agent()` constructor call.
- **Task Config**: A YAML entry in `config/tasks.yaml` defining a CrewAI task with description, expected_output, assigned agent, and optional output configuration. Maps to a `crewai.Task()` constructor call.
- **Crew Config**: A YAML file defining the top-level crew orchestration: which agents and tasks to include, process mode, and settings. Maps to a `@CrewBase` decorated class with `@agent`, `@task`, and `@crew` methods.
- **Generated Artifact**: A Python source file (`.py`) containing imports and CrewAI class/instance definitions that can be executed or imported.

## Success Criteria

### Measurable Outcomes

- **SC-001**: A standard 3-agent, 5-task CrewAI project can be converted from YAML to valid Python in under 5 seconds on a developer machine
- **SC-002**: Generated Python for agents, tasks, and crew wiring is syntactically correct — zero syntax errors regardless of YAML content
- **SC-003**: A user familiar with CrewAI concepts but not Python can set up a complete multi-agent crew using only YAML files in under 10 minutes
- **SC-004**: Each YAML conversion produces an independently importable Python module (no missing imports, no unresolved references)

## Assumptions

- Users define agents and tasks in separate YAML files (`config/agents.yaml`, `config/tasks.yaml`) following CrewAI standard conventions
- The `crew.yaml` file serves as the orchestration layer referencing agents/tasks by name, not embedding their full definitions
- Users who need full CrewAI flexibility (custom decorators, callbacks, complex tool configurations) will still write Python — YAML conversion covers the standard 80% use case
- CrewAI's `@CrewBase` decorator pattern is the target for crew wiring — not raw `Crew()` initialization
- Generated Python files are meant to be inspected, tested, and version-controlled — users own the output
- Referenced LLMs from `config/llms.yaml` are assumed to be already converted via `agentbook llm` and available as Python imports
