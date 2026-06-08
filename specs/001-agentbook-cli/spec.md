# Feature Specification: AgentBook CLI Tool

**Feature Branch**: `001-agentbook-cli`

**Created**: 2026-06-08

**Status**: Draft

**Input**: User description: "I want a most simple way to make user more easily learn and use crewai. crewai only use YAML to define agents.yaml and tasks.yaml, but the workflow and some others are still python native. I want a agentbook cli tool act like ansible-playbook, it can read flows.yaml then base on a jinja2 template to convert the flows.yaml to crewai's flow."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Define a Simple Workflow and Run It (Priority: P1)

A user writes a `flows.yaml` file defining a multi-step AI workflow (without writing any Python), then runs the `agentbook` CLI to convert and execute it as a CrewAI flow.

**Why this priority**: This is the core value proposition — eliminating the need for Python boilerplate in CrewAI workflow definition. Without this, the tool doesn't exist.

**Independent Test**: Can be fully tested by writing a 3-step flows.yaml (fetch data, analyze, report) and running `agentbook run flows.yaml` to verify a CrewAI flow is created and produces valid output.

**Acceptance Scenarios**:

1. **Given** a file `flows.yaml` with a name, mode, and 2+ tasks using Jinja2 variables, **When** user runs `agentbook run flows.yaml`, **Then** the CLI outputs a CrewAI flow and executes it successfully
2. **Given** a `flows.yaml` with invalid YAML syntax, **When** user runs `agentbook run flows.yaml`, **Then** the CLI reports a clear parse error with line number and halts
3. **Given** user wants to see the generated flow code without running it, **When** user runs `agentbook generate flows.yaml`, **Then** the generated CrewAI Python code is printed to stdout

---

### User Story 2 - Customize Code Generation via Templates (Priority: P2)

A user with specific needs customizes the Jinja2 template used to generate CrewAI flow code, adapting the output to their project conventions or adding custom logic.

**Why this priority**: Template customization unlocks power users but is not required for the initial experience. The built-in template suffices for most users out of the box.

**Independent Test**: Can be tested by providing a custom template that wraps tasks in additional logging, then verifying the generated output includes the custom wrapper.

**Acceptance Scenarios**:

1. **Given** a custom Jinja2 template file specified via `--template` flag, **When** user runs `agentbook generate flows.yaml --template custom.j2`, **Then** the output is generated using the custom template instead of the default
2. **Given** a missing or invalid template path, **When** user runs `agentbook generate`, **Then** a descriptive error is shown and the default template is NOT overwritten

---

### User Story 3 - View Available Template Variables (Priority: P3)

A user new to the tool wants to understand what variables are available when writing `flows.yaml` without reading documentation.

**Why this priority**: Reduces the learning curve and documentation dependency but the same info is available via README.

**Independent Test**: Can be tested by running `agentbook --help` or `agentbook schema` and verifying it prints the expected flow structure and available variables.

**Acceptance Scenarios**:

1. **Given** no arguments, **When** user runs `agentbook --help`, **Then** it lists available commands (`run`, `generate`), `flows.yaml` format, template variables, and `{{ playbook_dir }}` usage

---

### Edge Cases

- Template variable `{{ playbook_dir }}` references a non-existent directory — CLI warns and uses current directory
- `flows.yaml` references an agent identifier that has no corresponding CrewAI agent definition — CLI errors with unresolved agent message
- Output of one task (`dest`) is referenced as `src` in a later task but the file is empty or missing — CLI detects downstream dependency gap before execution

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: CLI MUST accept a `flows.yaml` file path and produce a valid CrewAI flow
- **FR-002**: CLI MUST support `run` (generate + execute) and `generate` (output only) commands
- **FR-003**: System MUST process `flows.yaml` through Jinja2 template rendering before conversion
- **FR-004**: The default Jinja2 template MUST produce a valid CrewAI Flow class with `@start` / `@listen` decorator wiring
- **FR-005**: Template variable `{{ playbook_dir }}` MUST resolve to the directory containing `flows.yaml`
- **FR-006**: Tasks MUST support `agent`, `prompt`, `src`, `dest`, and `params` fields as defined in the AgentBook playbook schema
- **FR-007**: CLI MUST validate the YAML schema before attempting generation — report missing required fields
- **FR-008**: CLI MUST exit with non-zero code on any error (invalid YAML, missing file, generation failure)
- **FR-009**: Generated CrewAI flow MUST wire tasks in the order defined in `flows.yaml` when `mode: sequential`

### Key Entities *(include if feature involves data)*

- **Flow**: A named workflow with a mode (sequential, parallel) and a list of tasks. Maps to a CrewAI Flow class.
- **Task**: A single step within a flow, specifying an agent, a prompt, optional input/output file paths (src/dest), and optional parameters.
- **Agent**: A CrewAI agent referenced by identifier string (e.g., `esAgent`, `logAnalyzer`). Defined separately in the CrewAI project's `agents.yaml`.
- **Template**: A Jinja2 template that controls how the rendered flow is converted to CrewAI Python code. Ships with a sensible default.
- **Generated Artifact**: The Python source file (`.py`) produced by the generate command, containing a valid CrewAI Flow.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A 3-task flows.yaml can be converted to a runnable CrewAI flow in under 5 seconds on a standard developer machine
- **SC-002**: The `agentbook run` command completes end-to-end (parse → render → generate → execute) for flows up to 10 tasks
- **SC-003**: A user with no CrewAI Python experience can write a working 3-task workflow in under 10 minutes using only flows.yaml and the README
- **SC-004**: Generated CrewAI flow code is syntactically valid Python and passes CrewAI's own validation (no syntax errors)

## Assumptions

- Users have Python 3.10+ and `crewai>=1.14.0` installed
- The default Jinja2 template targets CrewAI Flow API (`@start`, `@listen`, `Flow[State]`) — not raw Crews
- Agent definitions (role, goal, backstory) are managed separately in the CrewAI project's `config/agents.yaml` — the flows.yaml only references agent identifiers
- The tool is distributed as a Python package installable via `uv tool install agentbook` or `pip install agentbook`
- The generated flow code is meant to be inspected and version-controlled — not treated as opaque binary
