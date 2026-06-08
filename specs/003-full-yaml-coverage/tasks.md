---

description: "Task list for Full YAML Coverage for CrewAI feature"

# Tasks: Full YAML Coverage for CrewAI

**Input**: Design documents from `/specs/003-full-yaml-coverage/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, quickstart.md

**Tests**: Not included — test tasks not requested in the specification.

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

**Purpose**: Core data models, parsers, validators, and templates that MUST be complete before ANY user story

- [ ] T001 Create AgentConfig dataclass in src/agentbook/core/agent_config.py (fields: name, role, goal, backstory, llm, tools, verbose, allow_delegation, max_iter, max_rpm, max_execution_time, memory, knowledge_sources, cache, allow_code_execution, max_retry_limit, respect_context_window, planning, function_calling_llm, system_template, prompt_template, response_template)
- [ ] T002 [P] Create TaskConfig dataclass in src/agentbook/core/task_config.py (fields: name, description, expected_output, agent, context, tools, output_file, output_json, output_pydantic, human_input, async_execution, callback, guardrail, guardrail_max_retries, markdown)
- [ ] T003 [P] Create agent YAML parser in src/agentbook/core/agent_parser.py (reads config/agents.yaml, validates top-level agents key, returns list of AgentConfig)
- [ ] T004 [P] Create task YAML parser in src/agentbook/core/task_parser.py (reads config/tasks.yaml, validates top-level tasks key, returns list of TaskConfig)
- [ ] T005 [P] Create agent config validator in src/agentbook/core/agent_validator.py (validates name is Python identifier, role/goal/backstory non-empty, warns on unknown fields)
- [ ] T006 [P] Create task config validator in src/agentbook/core/task_validator.py (validates name is Python identifier, description/expected_output non-empty, warns on unknown fields)
- [ ] T007 [P] Create default agent Jinja2 template in src/agentbook/templates/agent_default.j2
- [ ] T008 [P] Create default task Jinja2 template in src/agentbook/templates/task_default.j2

**Checkpoint**: Foundation ready — agent/task data models, parsers, validators, and templates all exist

---

## Phase 3: User Story 1 - Convert Agents YAML to Python (Priority: P1) 🎯 MVP

**Goal**: Users can write `config/agents.yaml` and run `agentbook agents config/agents.yaml` to generate valid CrewAI Agent Python code

**Independent Test**: Write a 3-agent YAML with role/goal/backstory/llm/tools, run converter, verify output is valid Python with `from crewai import Agent` and one `Agent()` per agent

### Implementation for User Story 1

- [ ] T009 [US1] Implement agent generator dispatch in src/agentbook/core/generator.py — add `generate_agent_code(configs: list[AgentConfig], template_name: str | None = None) -> str` function
- [ ] T010 [P] [US1] Create `agentbook agents` CLI command in src/agentbook/cli/commands/agents.py (parse args, call parser → validator → generator, output)
- [ ] T011 [US1] Register the `agents` command on the Click group in src/agentbook/cli/main.py
- [ ] T012 [US1] Add `--output` / `-o` flag to the agents command (write to file instead of stdout)
- [ ] T013 [US1] Add `--template` flag to the agents command (custom Jinja2 template)

**Checkpoint**: `agentbook agents config/agents.yaml` works end-to-end

---

## Phase 4: User Story 2 - Convert Tasks YAML to Python (Priority: P1)

**Goal**: Users can write `config/tasks.yaml` and run `agentbook tasks config/tasks.yaml` to generate valid CrewAI Task Python code

**Independent Test**: Write a 3-task YAML referencing agents by name, run converter, verify output is valid Python with `from crewai import Task` and one `Task()` per task

### Implementation for User Story 2

- [ ] T014 [US2] Implement task generator dispatch in src/agentbook/core/generator.py — add `generate_task_code(configs: list[TaskConfig], template_name: str | None = None) -> str` function
- [ ] T015 [P] [US2] Create `agentbook tasks` CLI command in src/agentbook/cli/commands/tasks.py (parse args, call parser → validator → generator, output)
- [ ] T016 [US2] Register the `tasks` command on the Click group in src/agentbook/cli/main.py
- [ ] T017 [US2] Add `--output` / `-o` flag to the tasks command
- [ ] T018 [US2] Add `--template` flag to the tasks command

**Checkpoint**: `agentbook tasks config/tasks.yaml` works end-to-end

---

## Phase 5: User Story 3 - Orchestrate a Full Crew Setup from YAML (Priority: P2)

**Goal**: Users can write a `crew.yaml` file and run `agentbook setup crew.yaml` to generate a complete `crew.py` with `@CrewBase` wiring

**Independent Test**: Write a 2-agent + 2-task crew.yaml, run converter, verify output has `@CrewBase`, `@agent`, `@task`, and `@crew` decorators with proper wiring

### Implementation for User Story 3

- [ ] T019 [US3] Create CrewConfig dataclass in src/agentbook/core/crew_config.py (fields: name, process, verbose, memory, agents_config, tasks_config, agents list, tasks list, output_log_file, full_output)
- [ ] T020 [US3] Create crew YAML parser in src/agentbook/core/crew_parser.py (reads crew.yaml, validates crew key, returns CrewConfig)
- [ ] T021 [US3] Create crew config validator in src/agentbook/core/crew_validator.py (validates name, process mode, agents/tasks lists non-empty, reference resolution)
- [ ] T022 [US3] Create default crew Jinja2 template in src/agentbook/templates/crew_default.j2
- [ ] T023 [US3] Implement crew generator dispatch in src/agentbook/core/generator.py — add `generate_crew_code(config: CrewConfig, template_name: str | None = None) -> str` function
- [ ] T024 [P] [US3] Create `agentbook setup` CLI command in src/agentbook/cli/commands/setup.py (parse args, call parser → validator → generator, output)
- [ ] T025 [US3] Register the `setup` command on the Click group in src/agentbook/cli/main.py
- [ ] T026 [US3] Add `--output` / `-o` flag to the setup command
- [ ] T027 [US3] Add `--template` flag to the setup command
- [ ] T028 [US3] Add `--with-configs` flag to setup command (generates agents.py and tasks.py alongside crew.py)

**Checkpoint**: `agentbook setup crew.yaml --with-configs -o src/` generates agents.py, tasks.py, and crew.py

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T029 Update AGENTS.md with documentation for the new agents/tasks/setup commands and their YAML formats
- [ ] T030 Verify no regressions in existing commands (run, generate, llm)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Already complete
- **Foundational (Phase 2)**: Independent — can start immediately
- **User Stories (Phase 3-5)**: All depend on Foundational completion
  - US1 (P1) and US2 (P1) are independent of each other
  - US3 (P2) builds on patterns from US1 and US2
- **Polish (Final Phase)**: Depends on all user stories being complete

### User Story Dependencies

- **US1 (P1)**: Can start after Phase 2 — independent of other stories
- **US2 (P1)**: Can start after Phase 2 — independent of other stories
- **US3 (P2)**: Can start after Phase 2 — benefits from US1/US2 patterns but not strictly blocked

### Parallel Opportunities

- T001 (AgentConfig) and T002 (TaskConfig) can run in parallel
- T003-T006 (parsers + validators) can all run in parallel
- T007 (agent template) and T008 (task template) can run in parallel
- T009-T013 (US1) and T014-T018 (US2) can proceed in parallel after Phase 2
- T019-T028 (US3) can start independently of US1/US2 completion

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 2: Foundational
2. Complete Phase 3: User Story 1 (agents)
3. **STOP and VALIDATE**: Test `agentbook agents config/agents.yaml` end-to-end

### Incremental Delivery

1. Complete Foundational → Foundation ready
2. Add User Story 1 (agents) → Test → Demo
3. Add User Story 2 (tasks) → Test → Demo
4. Add User Story 3 (crew setup) → Test → Demo

### Parallel Strategy

1. Complete Phase 2: Foundational (all 8 foundational tasks can run in parallel)
2. Phase 3 (US1) and Phase 4 (US2) can proceed in parallel
3. Phase 5 (US3) after either US1 or US2 are done (for pattern reference)

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- No test tasks generated — spec did not request tests
