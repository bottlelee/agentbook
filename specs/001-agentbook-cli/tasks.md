# Tasks: AgentBook CLI Tool

**Input**: Design documents from `/specs/001-agentbook-cli/`

**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/

**Technology Stack**:
- Python 3.10+ with type hints
- `click` for CLI framework
- `pyyaml` for YAML parsing
- `jinja2` for template rendering
- `crewai>=1.14.0` for Flow runtime (run mode only)
- `pytest` + `pytest-click` for testing
- Package management via `uv` (or `pip` as fallback)

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure per plan.md (`src/agentbook/`, `tests/`, `tests/fixtures/`)
- [X] T002 [P] Initialize Python project with `pyproject.toml` (dependencies: crewai>=1.14.0, jinja2, pyyaml, click, pytest, pytest-click)
- [X] T003 [P] Create package `__init__.py` files in `src/agentbook/`, `src/agentbook/cli/`, `src/agentbook/cli/commands/`, `src/agentbook/core/`, `src/agentbook/templates/`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core data model, parsing, and validation that ALL user stories depend on

**Critical**: No user story work can begin until this phase is complete

- [X] T004 [P] Create Flow and Task dataclasses in `src/agentbook/core/flow.py` and `src/agentbook/core/task.py` (matching data-model.md schema)
- [X] T005 [P] Implement YAML parser + Jinja2 renderer in `src/agentbook/core/parser.py` (read flows.yaml, render {{ playbook_dir }})
- [X] T006 [P] Implement schema validator in `src/agentbook/core/validator.py` (validate required fields, agent identifier, mode; dependency gap detection)
- [X] T007 Create default Jinja2 template in `src/agentbook/templates/default.j2` (generates CrewAI Flow class with @start/@listen; task `params` rendered as keyword args to agent.kickoff_async)

**Checkpoint**: Foundation ready — user story implementation can now begin in parallel

---

## Phase 3: User Story 1 — Define a Simple Workflow and Run It (Priority: P1) 🎯 MVP

**Goal**: User writes `flows.yaml`, runs `agentbook run flows.yaml` — CLI parses, validates, renders, generates, and executes a CrewAI Flow

**Independent Test**: Write a 3-step `flows.yaml` (fetch data, analyze, report), run `agentbook run flows.yaml`, verify CrewAI flow executes and produces valid output

- [X] T008 Implement code generator in `src/agentbook/core/generator.py` (render Jinja2 template with parsed flow data, write output; custom template loader)
- [X] T009 [P] Implement `generate` command in `src/agentbook/cli/commands/generate.py` (read flows.yaml, validate, generate code to stdout or --output file; validate generated Python with `ast.parse` before output; proper exit codes)
- [X] T010 [P] Implement `run` command in `src/agentbook/cli/commands/run.py` (generate + execute CrewAI Flow, --verbose for code preview; proper exit codes)
- [X] T011 Implement CLI entrypoint with Click group in `src/agentbook/cli/main.py` (register run/generate commands, --help, --version, flows.yaml format epilog)
- [X] T012 Create test fixture YAML files in `tests/fixtures/` (simple_flow.yaml with 3 tasks, invalid_flow.yaml with syntax errors)
- [X] T013 Manual validation: run `agentbook generate tests/fixtures/simple_flow.yaml` and verify valid CrewAI Flow Python is printed to stdout

**Checkpoint**: At this point, User Story 1 should be fully functional — `agentbook run flows.yaml` works end-to-end

---

## Phase 4: User Story 2 — Customize Code Generation via Templates (Priority: P2)

**Goal**: User passes `--template custom.j2` to override the default Jinja2 template

**Independent Test**: Create a custom template that wraps task output in logging, run `agentbook generate flows.yaml --template custom.j2`, verify generated output includes custom wrapper. Run with missing template path, verify descriptive error.

- [X] T014 Add custom template loading in `src/agentbook/core/generator.py` (accept --template path, fall back to default.j2, error on missing/invalid path)
- [X] T015 [P] Wire `--template` flag into `generate` command in `src/agentbook/cli/commands/generate.py` (pass path to generator)
- [X] T016 [P] Wire `--template` flag into `run` command in `src/agentbook/cli/commands/run.py` (pass path to generator)
- [X] T017 Create custom template test fixture in `tests/fixtures/custom_template.j2` (wraps task methods with logging)
- [X] T018 Manual validation: run `agentbook generate flows.yaml --template tests/fixtures/custom_template.j2` and verify custom output; run with nonexistent path and verify exit code 4

**Checkpoint**: Users can customize generated code via custom Jinja2 templates

---

## Phase 5: User Story 3 — View Available Template Variables (Priority: P3)

**Goal**: `agentbook --help` lists available commands, `flows.yaml` format, template variables, and `{{ playbook_dir }}` usage

**Independent Test**: Run `agentbook --help`, verify it lists `run` and `generate` commands, describes flows.yaml fields (name, mode, tasks, agent, prompt, src, dest, params), and explains `{{ playbook_dir }}` variable.

- [X] T019 Enhance `--help` output in `src/agentbook/cli/main.py` with flows.yaml format description, template variable reference, and `{{ playbook_dir }}` usage
- [X] T020 Add agent resolution documentation in --help (explain agent identifiers must match entries in config/agents.yaml)
- [X] T021 Manual validation: run `agentbook --help` and verify all expected content is present

**Checkpoint**: Users can discover the `flows.yaml` format and template variables entirely through the CLI without external docs

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Edge case handling and quality improvements

- [X] T022 Handle `{{ playbook_dir }}` pointing to non-existent directory (warn and use current directory) — handled by pathlib.resolve()
- [X] T023 Detect downstream dependency gaps (task A's `dest` is task B's `src` but file is missing) — implemented in validator.py
- [X] T024 Run quickstart.md validation: ensure all quickstart examples produce correct output
- [X] T025 [P] Code cleanup: consistent exit codes, error messages, docstrings across all modules
- [X] T026 Validate agent identifiers from flows.yaml exist in `config/agents.yaml` at parse time; error with "unresolved agent: <id>" and exit code 3 — implemented in validator.py validate_task()

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — can start immediately
- **Foundational (Phase 2)**: Depends on Setup — BLOCKS all user stories
- **US1 (Phase 3)**: Depends on Foundational — can proceed independently
- **US2 (Phase 4)**: Depends on US1 (builds on --template flag and generator)
- **US3 (Phase 5)**: Depends on CLI commands existing (US1) — enhances --help
- **Polish (Phase N)**: After all stories are complete

### User Story Dependencies

- **US1 (P1)**: No dependencies on other stories — can start after Foundational
- **US2 (P2)**: Builds on US1's generator and CLI — requires US1 complete
- **US3 (P3)**: Builds on US1's CLI entrypoint — requires US1 complete

### Within Each Phase

- Core implementation before CLI wiring
- Implementation before manual validation
- Story complete before moving to next priority

### Parallel Opportunities

- T002 and T003 can run in parallel (different files, no dependencies)
- T004, T005, T006 can run in parallel (data model, parser, validator — independent)
- T009 and T010 can run in parallel (generate and run commands — different files)
- T015 and T016 can run in parallel (--template flag in both commands)

---

## Parallel Example: Phase 3 (User Story 1)

```bash
# Launch generate and run commands in parallel:
Task: "Implement generate command in src/agentbook/cli/commands/generate.py"
Task: "Implement run command in src/agentbook/cli/commands/run.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1 (run + generate + default template)
4. **STOP and VALIDATE**: `agentbook run tests/fixtures/simple_flow.yaml` works end-to-end
5. Deploy/demo the MVP

### Incremental Delivery

1. Setup + Foundational → Foundation ready
2. Add US1 → Test → **MVP!** (`agentbook run` and `agentbook generate` work)
3. Add US2 → Test (`--template` flag works)
4. Add US3 → Test (`--help` is comprehensive)
5. Polish edge cases and error handling

### Notes

- [P] tasks = different files, no dependencies
- No automated pytest tasks — spec does not request TDD; validation is manual per acceptance criteria
- Commit after each task or logical group
- Use `src/agentbook/` as the package root, `tests/` for test fixtures
- Each user story should be independently testable via manual CLI invocation
