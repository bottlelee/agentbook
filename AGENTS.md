# AgentBook

AgentBook is a YAML-driven playbook engine inspired by Ansible's syntax, powered by CrewAI for AI workflow automation. Playbooks define tasks with Jinja2 templating and are converted to CrewAI crews at runtime.

## Core Architecture

| Ansible concept | AgentBook / CrewAI equivalent |
|---|---|
| Playbook | YAML file with `name`, `mode`, `tasks` list |
| Task | `agent`, `prompt`, `src`/`dest` paths, optional `params` |
| Modules | CrewAI agents (e.g., `esAgent`, `logAnalyzer`) |
| Variables | Jinja2 templates (`{{ playbook_dir }}`, etc.) |
| Sequential execution | `mode: sequential` (default) |
| Agent config | `config/agents.yaml` (CrewAI project convention) |
| Task config | `config/tasks.yaml` (CrewAI project convention) |

## Playbook Structure

```yaml
- name: <playbook_name>
  mode: sequential
  tasks:
    - name: <task_name>
      agent: <agent_identifier>       # maps to a CrewAI agent
      prompt: |                       # instruction LLM executes
        <natural language task description>
      src:  "{{ playbook_dir }}/path"  # optional input file
      dest: "{{ playbook_dir }}/path"  # expected output file
      params:                         # optional key-value for agent use
        key: value
```

## How Execution Works

1. AgentBook reads the YAML playbook
2. Jinja2 renders templates (e.g., `{{ playbook_dir }}`) into concrete values
3. Rendered playbook is converted to CrewAI agents + tasks
4. CrewAI executes tasks in order, passing outputs between steps via `src`/`dest`

## Research Policy

Before making any architectural or implementation decisions, always do deep research using current sources: official CrewAI documentation (docs.crewai.com), the crewAIInc/crewAI GitHub repo (releases, issues, recent commits), relevant articles from the last 3 months, and Stack Overflow. Analyze search results critically — verify claims against executable sources of truth before acting. Never assume outdated APIs, deprecated features, or stale behavior.

## Development

- **Dependencies**: Requires `crewai>=1.14.0` and `jinja2` installed. Python 3.10+ (CrewAI requires >=3.10 <3.14). CrewAI standard tooling uses `uv` (not pip) — install with `uv tool install crewai` and add deps via `uv add`.
- **No build step**: Playbooks are YAML, not compiled code. Validation is runtime.
- **Agent definitions** live separately from playbooks — the `agent` field references an identifier that must resolve to a configured CrewAI agent at runtime.
- **CrewAI project pattern**: Agents are defined in `config/agents.yaml`, tasks in `config/tasks.yaml`, wired together in `crew.py` via `@CrewBase` decorators (`@agent`, `@task`, `@crew`). AgentBook's identifier-based resolution maps to this pattern.
- **For complex workflows**: CrewAI recommends wrapping Crews in Flows (event-driven orchestration with state management, persistence via `@persist`, and conditional branching via `@router`). AgentBook can use Flows under the hood while keeping the playbook YAML API simple.

## LLM Configuration

AgentBook can convert `config/llms.yaml` to native CrewAI Python code with the `agentbook llm` command:

```bash
# Generate LLM Python code
agentbook llm config/llms.yaml

# Write to file
agentbook llm config/llms.yaml -o src/llms.py

# Generate module with __all__ exports
agentbook llm config/llms.yaml --module -o src/llms.py

# Use custom Jinja2 template
agentbook llm config/llms.yaml --template my_template.j2
```

### LLMs YAML Format

```yaml
# config/llms.yaml
llms:
  - name: fast_llm              # Required: valid Python identifier
    model: gpt-4o-mini           # Required: model identifier
    provider: openai             # Optional: provider name (default: "openai")
    temperature: 0.3             # Optional: sampling temperature
    max_tokens: 4096             # Optional: max tokens to generate

  - name: smart_llm
    model: claude-sonnet-4-20250514
    provider: anthropic
    temperature: 0.7
```

Supported fields map directly to the CrewAI `LLM()` constructor: `model`, `provider`, `temperature`, `max_tokens`, `top_p`, `timeout`, `api_key`, `base_url`, `api_base`, `api_version`, `seed`, `presence_penalty`, `frequency_penalty`, `stop`, `reasoning_effort`, `stream`.

## Speckit Workflow

This repo uses speckit-driven feature development via `.opencode/commands/speckit.*`. See skill plugins for workflow details. Git hooks auto-commit at each speckit stage (configured in `.specify/extensions.yml`).

<!-- SPECKIT START -->
### Current Plan

- **Feature**: Full YAML Coverage for CrewAI
- **Plan**: specs/003-full-yaml-coverage/plan.md
- **Spec**: specs/003-full-yaml-coverage/spec.md
<!-- SPECKIT END -->
