# Data Model: Agent, Task, and Crew Configurations

## AgentConfig

A single agent configuration entry parsed from `config/agents.yaml`.

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| `name` | `str` | Yes | — | Python-safe identifier for agent variable |
| `role` | `str` | Yes | — | Role of the agent |
| `goal` | `str` | Yes | — | Objective of the agent |
| `backstory` | `str` | Yes | — | Backstory of the agent |
| `llm` | `str` | No | `None` | LLM name reference (matches llms.yaml) |
| `tools` | `list[str]` | No | `[]` | Tool name references |
| `verbose` | `bool` | No | `False` | Enable verbose mode |
| `allow_delegation` | `bool` | No | `False` | Allow task delegation |
| `max_iter` | `int` | No | `25` | Max iterations |
| `max_rpm` | `int` | No | `None` | Max requests per minute |
| `max_execution_time` | `int` | No | `None` | Max execution time in seconds |
| `memory` | `bool` | No | `None` | Enable agent memory |
| `knowledge_sources` | `list[str]` | No | `None` | Knowledge source names |
| `cache` | `bool` | No | `True` | Enable tool result caching |
| `allow_code_execution` | `bool` | No | `False` | Allow code execution |
| `max_retry_limit` | `int` | No | `2` | Max retries on error |
| `respect_context_window` | `bool` | No | `True` | Summarize if context window exceeded |
| `planning` | `bool` | No | `False` | Enable planning before execution |
| `function_calling_llm` | `str` | No | `None` | LLM for tool calling |
| `system_template` | `str` | No | `None` | System format template |
| `prompt_template` | `str` | No | `None` | Prompt format template |
| `response_template` | `str` | No | `None` | Response format template |

## TaskConfig

A single task configuration entry parsed from `config/tasks.yaml`.

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| `name` | `str` | Yes | — | Python-safe identifier for task variable |
| `description` | `str` | Yes | — | Task description |
| `expected_output` | `str` | Yes | — | Expected output description |
| `agent` | `str` | No | `None` | Agent name reference (matches agents.yaml) |
| `context` | `list[str]` | No | `[]` | Task name references for context |
| `tools` | `list[str]` | No | `[]` | Tool name references |
| `output_file` | `str` | No | `None` | File path for output |
| `output_json` | `str` | No | `None` | Pydantic model name for JSON output |
| `output_pydantic` | `str` | No | `None` | Pydantic model name for Pydantic output |
| `human_input` | `bool` | No | `False` | Require human input |
| `async_execution` | `bool` | No | `False` | Execute asynchronously |
| `callback` | `str` | No | `None` | Callback function name |
| `guardrail` | `str` | No | `None` | Guardrail description or function name |
| `guardrail_max_retries` | `int` | No | `3` | Max guardrail retries |
| `markdown` | `bool` | No | `False` | Format output in markdown |

## CrewConfig

A crew orchestration entry parsed from `crew.yaml`.

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| `name` | `str` | Yes | — | Python class name for the crew |
| `process` | `str` | No | `sequential` | Process mode: sequential or hierarchical |
| `verbose` | `bool` | No | `False` | Enable verbose mode |
| `memory` | `bool` | No | `False` | Enable crew memory |
| `agents_config` | `str` | No | `"config/agents.yaml"` | Path to agents config |
| `tasks_config` | `str` | No | `"config/tasks.yaml"` | Path to tasks config |
| `agents` | `list[str]` | Yes | — | Agent name references to include |
| `tasks` | `list[str]` | Yes | — | Task name references to include |
| `output_log_file` | `str` | No | `None` | Log file path |
| `full_output` | `bool` | No | `False` | Return full output |

## Validation Rules

### AgentConfig
- `name` must be a valid Python identifier
- `role`, `goal`, `backstory` must be non-empty strings
- Unknown YAML keys generate warnings but don't block generation

### TaskConfig
- `name` must be a valid Python identifier
- `description` and `expected_output` must be non-empty strings
- `agent` references must match an agent defined in agents.yaml (validated at generation time)
- Unknown YAML keys generate warnings but don't block generation

### CrewConfig
- `name` must be a valid Python identifier
- `process` must be one of: `sequential`, `hierarchical`
- `agents` and `tasks` lists must be non-empty
- Each agent/task reference must resolve to a known entry (validated at generation time)

## Relationship Diagram

```
llms.yaml ──> LLMConfig             (handled by agentbook llm)
agents.yaml ──> AgentConfig          (handled by agentbook agents)
tasks.yaml ──> TaskConfig            (handled by agentbook tasks)
crew.yaml ──> CrewConfig             (handled by agentbook setup)
                 │
                 ├── references agents by name ──> AgentConfig[].name
                 ├── references tasks by name  ──> TaskConfig[].name
                 └── may reference llms.yaml path ──> LLM imports
```
