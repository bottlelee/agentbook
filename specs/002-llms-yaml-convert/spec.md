# Feature Specification: LLM YAML to Python Converter

**Feature Branch**: `002-llms-yaml-convert`

**Created**: 2026-06-08

**Status**: Draft

**Input**: User description: "I want agentbook can convert config/llms.yaml to crewai native python file"

## User Scenarios & Testing

### User Story 1 - Define LLMs in YAML and Convert to Python (Priority: P1)

A user writes a `config/llms.yaml` file defining one or more LLM configurations (model, provider, temperature, etc.), then runs a single `agentbook` command to convert it to a valid CrewAI Python file with `LLM()` instances.

**Why this priority**: This is the core value — eliminating the need for Python boilerplate when defining CrewAI LLM configurations. Without this, the feature doesn't exist.

**Independent Test**: Can be fully tested by writing a 3-entry `config/llms.yaml` (GPT-4o, Claude, Gemini) and running the converter command to verify valid CrewAI Python is produced.

**Acceptance Scenarios**:

1. **Given** a file `config/llms.yaml` defining 3 LLMs with different providers and parameters, **When** user runs the converter command, **Then** the CLI outputs valid Python code with `from crewai import LLM` and one `LLM()` instance per entry
2. **Given** a `config/llms.yaml` with invalid YAML syntax, **When** user runs the converter command, **Then** the CLI reports a clear parse error with line number and halts
3. **Given** a `config/llms.yaml` missing required fields (e.g., no model name), **When** user runs the converter command, **Then** the CLI reports which fields are missing

### User Story 2 - Generate an LLM Init Module (Priority: P2)

A user generates a complete `llms.py` module that not only defines individual `LLM()` instances but also exports them with named constants (e.g., `GPT4O = LLM(model="gpt-4o")`) for easy reuse across their CrewAI project.

**Why this priority**: Improves organization and reusability but is not required for the basic conversion to work.

**Independent Test**: Can be tested by providing a 2-entry llms.yaml and verifying the output includes both named constants and proper imports.

**Acceptance Scenarios**:

1. **Given** a `config/llms.yaml` with entries named `fast_llm` and `smart_llm`, **When** user runs the converter with `--module` flag, **Then** the output exports `fast_llm = LLM(...)` and `smart_llm = LLM(...)` as module-level constants

### User Story 3 - Customize Output via Template (Priority: P3)

A user provides a custom Jinja2 template to control how the LLM Python code is generated, adapting the output to their project conventions.

**Why this priority**: Power-user feature that doesn't block the basic workflow.

**Independent Test**: Can be tested by providing a custom template that wraps each LLM in a factory function and verifying the output matches.

**Acceptance Scenarios**:

1. **Given** a custom Jinja2 template specified via `--template` flag, **When** user runs the converter, **Then** the output is generated using the custom template instead of the default

### Edge Cases

- `config/llms.yaml` references an unsupported provider — CLI warns and suggests using the generic provider format
- Required fields like `model` are missing — CLI reports validation error with field name
- Template variable `{{ llm_name }}` references a name that's not a valid Python identifier — CLI sanitizes or errors

## Requirements

### Functional Requirements

- **FR-001**: CLI MUST accept a `config/llms.yaml` file path and produce valid CrewAI Python code with `LLM()` instances
- **FR-002**: CLI MUST support an `llm` command (e.g., `agentbook llm config/llms.yaml`) separate from existing `run`/`generate` commands
- **FR-003**: The generated Python MUST import `LLM` from `crewai` and create one `LLM()` per entry in the YAML
- **FR-004**: The `config/llms.yaml` format MUST support at minimum: `name`, `model`, `provider`, `temperature`, `max_tokens`, `api_key`, `base_url`
- **FR-005**: CLI MUST validate the YAML schema before generation — report missing required fields (at minimum `model`)
- **FR-006**: CLI MUST exit with non-zero code on any error (invalid YAML, missing file, generation failure)
- **FR-007**: The command SHOULD support an optional `--output` flag to write to file instead of stdout
- **FR-008**: The default Jinja2 template SHOULD generate named constants (e.g., `gpt4o = LLM(model="gpt-4o")`) for each LLM entry by default
- **FR-009**: The command SHOULD support optional `--module` flag that generates a full module with all constants exported at module level

### Key Entities

- **LLMConfig**: A named LLM configuration from YAML with model name, provider, and optional parameters (temperature, max_tokens, api_key, base_url, etc.). Maps to a CrewAI `LLM()` constructor call.
- **LLM Registry**: The collection of LLM configurations defined in `config/llms.yaml`. Maps to a Python module file with named constants.
- **Generated Artifact**: The Python source file (`.py`) containing `from crewai import LLM` and one or more `LLM()` instances.

## Success Criteria

### Measurable Outcomes

- **SC-001**: A 3-entry `config/llms.yaml` can be converted to valid CrewAI Python in under 2 seconds on a standard developer machine
- **SC-002**: Generated Python code is syntactically valid and passes `ast.parse()` verification
- **SC-003**: A user with no CrewAI Python experience can define 3 LLMs in YAML and generate working Python in under 5 minutes
- **SC-004**: The generated Python file can be imported by a Python interpreter (with crewai installed) without errors

## Assumptions

- Users already have `crewai>=1.14.0` installed when importing the generated file
- The `LLM` class from `crewai` is the target — `from crewai import LLM`
- The YAML format follows the LLM class constructor parameters (model, temperature, etc.)
- The generated code is meant to be inspected and version-controlled — not treated as opaque binary
- Provider prefix format (`anthropic/claude-sonnet-4`) is supported directly by CrewAI's LLM factory
