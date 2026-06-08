# Quickstart: AgentBook CLI

## Prerequisites

- Python 3.10+
- CrewAI installed (`uv tool install crewai` or `pip install crewai>=1.14.0`)

## Install

```bash
pip install agentbook
# or
uv tool install agentbook
```

## Write Your First Workflow

Create a `flows.yaml`:

```yaml
name: hello_workflow
mode: sequential
tasks:
  - name: greet
    agent: assistant
    prompt: "Say hello to the user in a friendly way"
    dest: "{{ playbook_dir }}/output/greeting.txt"
```

## Run It

```bash
agentbook run flows.yaml
```

## View Generated Code Without Running

```bash
agentbook generate flows.yaml
```

## Customize Generation

```bash
agentbook generate flows.yaml --template my_template.j2 --output my_flow.py
```

## What's Next

- See `specs/001-agentbook-cli/` for full specification and design docs
- See `src/agentbook/` for source code
