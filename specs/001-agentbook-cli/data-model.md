# Data Model: flows.yaml Schema

## Overview

`flows.yaml` is the single input to the `agentbook` CLI. It defines a workflow
as a YAML document that maps to CrewAI's Flow + Agent + Task abstractions.

The model uses three entity types: **Flow**, **Task**, and **Agent** (referenced).

---

## Entity: Flow

A flow is the top-level document in `flows.yaml`.

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `name` | `string` | Yes | — | Human-readable name, used as the generated Flow class name |
| `mode` | `enum("sequential", "parallel")` | No | `"sequential"` | Execution mode; sequential maps to `@start`/`@listen` chain, parallel maps to concurrent `@start` methods merged via `@listen` |
| `tasks` | `list[Task]` | Yes | — | Ordered list of tasks to execute |
| `state` | `dict` | No | `{}` | Initial state values passed to the generated Flow constructor (key-value pairs) |

**Validation**:
- `name` must be a valid Python identifier (used as class name)
- `tasks` must contain at least 1 item
- `mode` must be one of `"sequential"` or `"parallel"`

---

## Entity: Task

A single step within a flow.

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `name` | `string` | Yes | — | Task name, used as generated method name |
| `agent` | `string` | Yes | — | Identifier referencing a CrewAI agent in `config/agents.yaml` |
| `prompt` | `string` | Yes | — | Natural language instruction passed to the agent |
| `src` | `string` | No | — | Input file path (Jinja2 template); read before executing task |
| `dest` | `string` | No | — | Output file path; write agent's result after execution |
| `params` | `dict` | No | `{}` | Optional key-value parameters forwarded to the agent |

**Validation**:
- `name` must be a valid Python method identifier
- `agent` must be a non-empty string
- `prompt` must be a non-empty string
- `src` and `dest` paths are rendered through Jinja2 before use
- If `src` is specified, the file must exist at generation/execution time; if `dest` is specified, the parent directory must exist

---

## Entity: Agent (Reference Only)

Agents are NOT defined in `flows.yaml`. They are referenced by the `agent` field
in each Task and must be defined externally in the CrewAI project's
`config/agents.yaml`.

**Resolution**: At code generation time, the tool emits an import/load statement
that resolves agent identifiers at runtime. If an agent identifier in `flows.yaml`
has no match in `config/agents.yaml`, the generated code will fail at CrewAI
initialization time with a clear error.

---

## YAML Example

```yaml
name: log_analysis_workflow
mode: sequential
state:
  input_dir: "/var/log"
tasks:
  - name: fetch_logs
    agent: esAgent
    prompt: "Fetch all ERROR-level logs from {{ state.input_dir }}"
    src: "{{ playbook_dir }}/config/queries/error_query.json"
    dest: "{{ playbook_dir }}/output/raw_logs.txt"
    params:
      query_type: elasticsearch
      max_results: 100

  - name: analyze_logs
    agent: logAnalyzer
    prompt: "Analyze the logs from the previous step for patterns"
    src: "{{ playbook_dir }}/output/raw_logs.txt"
    dest: "{{ playbook_dir }}/output/analysis.md"

  - name: generate_report
    agent: reporter
    prompt: "Generate a summary report from the analysis"
    src: "{{ playbook_dir }}/output/analysis.md"
    dest: "{{ playbook_dir }}/output/report.md"
```
