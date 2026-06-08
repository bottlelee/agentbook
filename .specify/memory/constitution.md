<!--
  Sync Impact Report:
  - Version change: 1.0.0 → 1.1.0 (MINOR)
    Rationale: New principle added (VI. Output Validation), Technical Constraints
    updated with verified CrewAI v1.14.x requirements, Research-Backed Decisions section added.
  - Modified principles:
      III. Jinja2 Templating → III. Jinja2 Templating (minor wording clarification)
      V.   Sequential Default → V. Sequential Default (added reference to Flows for parallel)
  - Added principles:
      VI.  Output Validation (guardrails over max_retries per current CrewAI API)
  - Added sections: Research-Backed Decisions
  - Templates requiring updates:
      .specify/templates/plan-template.md    ✅ no changes (generic Constitution Check gate)
      .specify/templates/spec-template.md   ✅ no changes needed
      .specify/templates/tasks-template.md  ✅ no changes needed
  - Deferred items: none

  Previous versions:
  - 1.0.0 (2025-06-09): Initial ratification, 5 principles.
-->

# AgentBook Constitution

## Core Principles

### I. YAML-First Playbooks

Every workflow is defined in a YAML playbook file. The syntax MUST remain close to Ansible conventions so users familiar with infrastructure automation can read and modify playbooks without a learning curve. No feature may introduce a secondary DSL or configuration language — YAML only.

### II. Agent Decoupling

Agent definitions MUST live separately from playbooks. Playbooks reference agents by identifier string (e.g., `esAgent`, `logAnalyzer`). The runtime resolver maps identifiers to concrete CrewAI agent instances using the recommended `CrewBase` decorator pattern or YAML config loading (`agents.yaml`). This keeps playbooks portable and allows agents to evolve without modifying playbook files.

### III. Jinja2 Templating

All playbooks are processed through Jinja2 before being passed to CrewAI. Variable interpolation (`{{ playbook_dir }}`, custom variables) MUST be supported. Templates must render to valid YAML — no raw template syntax should reach the execution layer. This is consistent with CrewAI's own variable system where `{variable}` placeholders in YAML configs are replaced at kickoff via `inputs`.

### IV. Declarative Semantics

Playbooks describe what must be done, not how to do it. The engine translates declarative task definitions into CrewAI crews or flows. Implementations MUST NOT require the playbook author to reference CrewAI classes, callbacks, decorators, or any Python code directly in YAML — those details belong in the runtime layer.

### V. Sequential Default

Tasks execute sequentially by default (`mode: sequential`). Parallel execution is an explicit opt-in via `mode` field changes. This ensures deterministic task ordering and predictable data flow through `src`/`dest` file chains. If CrewAI Flows are used under the hood, parallel branches must be opt-in only — sequential remains the declared default for playbook authors.

### VI. Output Validation

Tasks SHOULD support output validation guardrails. Following CrewAI's current API (`guardrail` / `guardrails` parameters, `guardrail_max_retries`), playbooks MAY declare validation functions or natural language criteria that the engine enforces between task steps. The deprecated `max_retries` attribute MUST NOT be used — guardrails are the mechanism for output quality control in all CrewAI v1.x versions.

## Technical Constraints

- **Runtime**: Python 3.10+ (CrewAI requires >=3.10 <3.14)
- **Core Dependencies**: `crewai>=1.14.0`, `jinja2`, `pyyaml`
- **Playbook Format**: YAML with Jinja2 templating processed at load time
- **Output Artifacts**: Tasks write intermediate and final outputs to files specified by `dest`. The engine MUST verify that each task's `src` resolves to a file produced by a prior task's `dest`, or is an existing path. This mirrors CrewAI's `output_file` / `context` task chaining.
- **No Build Step**: Playbooks are not compiled or transpiled. Validation happens at runtime before crew execution.
- **No Code Execution In Playbooks**: CrewAI removed `CodeInterpreterTool` and deprecated `allow_code_execution` as of v1.14.x. Playbook tasks MUST NOT expose code execution — if sandboxed execution is needed, it must go through an external service (E2B, Modal) configured as a CrewAI tool on the agent side.
- **Checkpointing Compatible**: The runtime layer SHOULD leverage CrewAI's built-in checkpointing (`checkpoint=True` or `CheckpointConfig`) so that long-running playbooks can resume from interruption without re-executing completed tasks.

## Research-Backed Decisions

These decisions are grounded in verified CrewAI documentation and changelog (current as of Jun 2026, v1.14.x):

- **Sequential Default**: CrewAI's `Process.sequential` is the default execution mode. This aligns with Ansible's sequential playbook philosophy and matches user expectations for infrastructure automation.
- **Agent Separation**: CrewAI recommends YAML configuration (`config/agents.yaml`, `config/tasks.yaml`) loaded by a `@CrewBase` decorated class. AgentBook's identifier-based resolution maps to this pattern — the engine resolves identifiers to agents defined in separate configuration.
- **Guardrails Over Retries**: As of v1.x, `max_retries` on tasks is deprecated in favor of `guardrail_max_retries` with function-based or LLM-based guardrails. This means output validation should be explicit, not implicit retry counts.
- **Flows For Complex Workflows**: CrewAI positions Flows (not raw Crews) as the "enterprise and production architecture" for multi-agent systems. If AgentBook needs conditional branching, routers, or persistence, it should use Flows under the hood — but the playbook YAML API remains simple and sequential-first.
- **Memory Is Optional**: CrewAI has built-in memory (short-term, long-term, entity) but it is opt-in via `memory=True`. AgentBook playbooks SHOULD NOT enable memory by default — users who need cross-task state beyond file I/O can opt in explicitly.

## Development Workflow

- Feature development follows the **speckit** workflow via `.opencode/commands/speckit.*` commands.
- Git hooks configured in `.specify/extensions.yml` auto-commit at each speckit stage (constitution, spec, plan, tasks, implement). The `auto_execute_hooks: true` setting means hooks run without prompting unless marked optional.
- Agent definitions and playbook files are versioned together. Breaking changes to the task schema MUST be documented and backward-compatible where feasible. All architectural decisions MUST reference current CrewAI documentation (not cached memory) before implementation.

## Governance

This constitution supersedes all other development practices in this repository. Amendments require:

1. A proposed change document that lists principles added, removed, or modified.
2. Migration plan if existing playbooks would break.
3. Version bump following semver rules (MAJOR for principle removal/redefinition, MINOR for additions/material expansion, PATCH for clarifications).

All feature work MUST pass the Constitution Check gate defined in the plan template before design begins. Complexity must be justified — no additional framework layers unless proven necessary by concrete requirements. All decisions MUST be verified against current CrewAI documentation and changelog, not assumed from prior knowledge.

**Version**: 1.1.0 | **Ratified**: 2025-06-09 | **Last Amended**: 2026-06-08