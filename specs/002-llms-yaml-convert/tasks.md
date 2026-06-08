---

description: "Task list for LLM YAML to Python converter feature"

# Tasks: LLM YAML to Python Converter

**Input**: Design documents from `/specs/002-llms-yaml-convert/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, quickstart.md

**Tests**: Not included — test tasks are not requested in the specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- Single Python project: `src/agentbook/` at repository root
- Tests: `tests/` at repository root (no test files for this feature)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: No new project setup needed — agentbook already exists with pyproject.toml, Click CLI, PyYAML, Jinja2, and `ast` as dependencies.

No tasks required.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

- [ ] T001 Create LLMConfig dataclass in src/agentbook/core/llm_config.py with fields matching data-model.md
- [ ] T002 [P] Create LLM YAML parser in src/agentbook/core/llm_parser.py (reads config/llms.yaml, validates structure, returns list of LLMConfig)
- [ ] T003 [P] Create LLM config validator in src/agentbook/core/llm_validator.py (validates name is Python identifier, model is non-empty, warns on unknown keys)
- [ ] T004 Create default LLM Jinja2 template in src/agentbook/templates/llm_default.j2

**Checkpoint**: Foundation ready — LLM data model, parser, validator, and template all exist

---

## Phase 3: User Story 1 - Define LLMs in YAML and Convert to Python (Priority: P1) 🎯 MVP

**Goal**: Users can write `config/llms.yaml` and run `agentbook llm config/llms.yaml` to generate valid CrewAI Python code

**Independent Test**: Write a 3-entry config/llms.yaml with different providers, run the converter, verify the output is valid Python (passes `ast.parse`) and contains LLM() instances

### Implementation for User Story 1

- [ ] T005 [US1] Implement generator dispatch in src/agentbook/core/generator.py — add `generate_llm_code(configs: list[LLMConfig], template_name: str | None = None) -> str` function
- [ ] T006 [P] [US1] Create `agentbook llm` CLI command in src/agentbook/cli/commands/llm.py (parse args, call parser → validator → generator, output to stdout)
- [ ] T007 [US1] Register the `llm` command on the Click group in src/agentbook/cli/main.py
- [ ] T008 [US1] Add `--output` / `-o` flag to the llm command (write to file instead of stdout)

**Checkpoint**: `agentbook llm config/llms.yaml` works end-to-end — parses YAML, validates, generates Python, outputs to stdout or file

---

## Phase 4: User Story 2 - Generate Module-Level Exports (Priority: P2)

**Goal**: Users can pass `--module` flag to generate a full Python module with named constants exported at module level

**Independent Test**: Run `agentbook llm config/llms.yaml --module -o llms.py` and verify the output contains `from crewai import LLM` and module-level constant assignments

### Implementation for User Story 2

- [ ] T009 [US2] Add `--module` flag to the `agentbook llm` command in src/agentbook/cli/commands/llm.py
- [ ] T010 [US2] Update generator to support module-level output in src/agentbook/core/generator.py (when module=True, add `__all__` export list and named constant assignments)

**Checkpoint**: `agentbook llm config/llms.yaml --module -o output.py` generates a proper Python module with exports

---

## Phase 5: User Story 3 - Custom Template Support (Priority: P3)

**Goal**: Users can pass `--template <path>` to use a custom Jinja2 template instead of the default

**Independent Test**: Create a custom template that wraps each LLM in a factory function, verify the output matches the custom template

### Implementation for User Story 3

- [ ] T011 [US3] [P] Add `--template` flag to the `agentbook llm` command in src/agentbook/cli/commands/llm.py
- [ ] T012 [US3] Wire custom template loading in generator (reuse CustomTemplateLoader pattern from existing generator.py)

**Checkpoint**: `agentbook llm config/llms.yaml --template custom.j2` generates output using the custom template

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T013 Update AGENTS.md with the new `agentbook llm` command and llms.yaml format documentation
- [ ] T014 Add `.gitignore` entry for generated Python files if not already present
- [ ] T015 Run lint and typecheck to verify no regressions

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — already complete
- **Foundational (Phase 2)**: No dependencies — can start immediately
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - US1 (P1) must be implemented first
  - US2 (P2) builds on US1
  - US3 (P3) builds on US1
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) — No dependencies on other stories
- **User Story 2 (P2)**: Depends on US1 (same CLI command, adds `--module` flag)
- **User Story 3 (P3)**: Depends on US1 (same CLI command, adds `--template` flag)

### Parallel Opportunities

- T002 and T003 (parser + validator) can run in parallel
- T006 (CLI command) can be created after foundational tasks are done
- T007 (register command) is trivial once T006 exists
- US2 and US3 both extend the CLI command — can be done in either order after US1

### Parallel Example: Foundational Phase

```bash
# Launch LLMConfig model + parser + validator + template together:
Task: "Create LLMConfig dataclass in src/agentbook/core/llm_config.py"
Task: "Create LLM YAML parser in src/agentbook/core/llm_parser.py"
Task: "Create LLM config validator in src/agentbook/core/llm_validator.py"
Task: "Create default LLM Jinja2 template in src/agentbook/templates/llm_default.j2"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 2: Foundational (LLMConfig, parser, validator, template)
2. Complete Phase 3: User Story 1 (CLI command, generator dispatch, output)
3. **STOP and VALIDATE**: Test `agentbook llm config/llms.yaml` end-to-end
4. Demo if ready

### Incremental Delivery

1. Complete Foundational → Foundation ready
2. Add User Story 1 → Test → Demo (MVP!)
3. Add User Story 2 (`--module`) → Test → Demo
4. Add User Story 3 (`--template`) → Test → Demo

### Parallel Strategy

With a single implementer:
1. Complete Foundational (T001-T004)
2. Complete US1 (T005-T008)
3. Add US2 and US3 in any order

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate independently
- No test tasks generated — spec did not request tests
