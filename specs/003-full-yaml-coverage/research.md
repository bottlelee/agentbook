# Research: Full YAML Coverage for CrewAI

## Decision: YAML-to-Parameter Mapping Strategy

**Decision**: Map YAML keys directly to CrewAI Python constructor keyword arguments for `Agent()`, `Task()`, and `@CrewBase` classes, using 1:1 naming with snake_case.

**Rationale**: Direct mapping reduces cognitive overhead. Users familiar with CrewAI's Python API recognize the field names. For common fields (role, goal, backstory, description, expected_output, etc.) the mapping is obvious.

## Decision: Agent Config Fields

From `crewai.Agent` (at `lib/crewai/.../agent/core.py:171` and `base_agent.py:173`):

**Required fields**: `role`, `goal`, `backstory`

**Common optional fields to support**:

| YAML field | LLM constructor param | Type | Default |
|---|---|---|---|
| `role` | `role` | `str` | required |
| `goal` | `goal` | `str` | required |
| `backstory` | `backstory` | `str` | required |
| `llm` | `llm` | `str \| BaseLLM \| None` | `None` |
| `tools` | `tools` | `list[str]` | `[]` |
| `verbose` | `verbose` | `bool` | `False` |
| `allow_delegation` | `allow_delegation` | `bool` | `False` |
| `max_iter` | `max_iter` | `int` | `25` |
| `max_rpm` | `max_rpm` | `int \| None` | `None` |
| `max_execution_time` | `max_execution_time` | `int \| None` | `None` |
| `memory` | `memory` | `bool \| Memory \| None` | `None` |
| `knowledge_sources` | `knowledge_sources` | `list` | `None` |
| `cache` | `cache` | `bool` | `True` |
| `allow_code_execution` | `allow_code_execution` | `bool` | `False` |
| `max_retry_limit` | `max_retry_limit` | `int` | `2` |
| `respect_context_window` | `respect_context_window` | `bool` | `True` |
| `code_execution_mode` | `code_execution_mode` | `str` | `"safe"` |
| `embedder` | `embedder` | `dict` | `None` |
| `function_calling_llm` | `function_calling_llm` | `str \| None` | `None` |
| `planning` | `planning` | `bool` | `False` |
| `system_template` | `system_template` | `str \| None` | `None` |
| `prompt_template` | `prompt_template` | `str \| None` | `None` |
| `response_template` | `response_template` | `str \| None` | `None` |

**Tool references**: Tools in YAML can be specified as a list of string names (e.g., `["search_tool", "web_scraper"]`). The generated code will import and assign them. For v1, tools are assumed to be defined in a `tools.py` module that users maintain manually.

## Decision: Task Config Fields

From `crewai.Task` (at `lib/crewai/.../task.py:114`):

**Required fields**: `description`, `expected_output`

**Common optional fields**:

| YAML field | Constructor param | Type | Default |
|---|---|---|---|
| `description` | `description` | `str` | required |
| `expected_output` | `expected_output` | `str` | required |
| `agent` | `agent` | `str \| None` | `None` (name reference) |
| `context` | `context` | `list[str]` | `[]` (task name references) |
| `tools` | `tools` | `list[str]` | `[]` (tool name references) |
| `output_file` | `output_file` | `str \| None` | `None` |
| `output_json` | `output_json` | `str \| None` | `None` (Pydantic model name) |
| `output_pydantic` | `output_pydantic` | `str \| None` | `None` (Pydantic model name) |
| `human_input` | `human_input` | `bool` | `False` |
| `async_execution` | `async_execution` | `bool` | `False` |
| `callback` | `callback` | `str \| None` | `None` (callback function name) |
| `name` | `name` | `str \| None` | `None` |
| `guardrail` | `guardrail` | `str \| None` | `None` |
| `guardrail_max_retries` | `guardrail_max_retries` | `int` | `3` |

## Decision: Crew Config (crew.yaml) Structure

**Decision**: `crew.yaml` references agents and tasks by name. It does NOT embed their definitions.

**Structure**:
```yaml
crew:
  name: MyCrew                    # Python class name
  process: sequential             # or hierarchical
  verbose: true
  memory: false
  agents_config: config/agents.yaml
  tasks_config: config/tasks.yaml
  agents:                         # References to agents defined in agents.yaml
    - researcher
    - analyst
    - writer
  tasks:                          # References to tasks defined in tasks.yaml
    - research_task
    - analysis_task
    - write_report
```

## Decision: @CrewBase Generation Pattern

**Decision**: Generate a class with `@CrewBase` decorator that has `@agent`, `@task`, and `@crew` methods referencing the generated Agent/Task instances.

**Example generated output**:
```python
"""Auto-generated crew from MyCrew — AgentBook CLI."""
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task

@CrewBase
class MyCrew:
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def researcher(self) -> Agent:
        return Agent(
            role="Researcher",
            goal="Find relevant information",
            backstory="Expert researcher with 10 years experience",
            verbose=True,
        )

    @task
    def research_task(self) -> Task:
        return Task(
            description="Research the given topic",
            expected_output="A comprehensive summary",
            agent=self.researcher(),
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
```

## Decision: Reference Resolution Strategy

**Decision**: String-based name references (agent names, task names, tool names, LLM names) are resolved at generation time by cross-referencing known configs. Unknown names generate a warning but don't block generation.

**Rationale**: The generated Python is meant to be inspected by the user. If a reference can't be resolved, the generated output uses a placeholder comment so the user knows where to fix it.

## Decision: LLM Reference in Agents

When an agent's `llm` field is a string name (e.g., `llm: fast_llm`), the generated code references `fast_llm` as if it were imported from a sibling module. This assumes the user has already run `agentbook llm config/llms.yaml -o src/llms.py`. The `setup` command with `--with-configs` can auto-detect and generate the LLM import.
