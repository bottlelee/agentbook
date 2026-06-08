# AgentBook

YAML-driven playbook engine for CrewAI workflow automation. Define multi-step AI workflows in `flows.yaml`, run with `agentbook run` — no Python boilerplate required.

## Quick Start

```yaml
# flows.yaml
name: research_workflow
mode: sequential
tasks:
  - name: research
    agent: researcher
    prompt: "Research the latest AI trends in 2026"
    dest: "{{ playbook_dir }}/output/research.md"

  - name: summarize
    agent: writer
    prompt: "Summarize the research into 3 bullet points"
    src: "{{ playbook_dir }}/output/research.md"
    dest: "{{ playbook_dir }}/output/summary.md"
```

```bash
agentbook run flows.yaml
```

## Installation

```bash
pip install agentbook
# or
uv tool install agentbook
```

## CLI Usage

```
Usage: agentbook [OPTIONS] COMMAND [ARGS]...

  AgentBook: YAML-driven CrewAI Flow generator.

Options:
  --version  Show version and exit.
  --help     Show this message and exit.

Commands:
  generate  Generate CrewAI Flow Python code from a flows.yaml file
  run       Generate and execute a CrewAI Flow from a flows.yaml file
```

### `agentbook generate`

Print generated CrewAI Flow Python code to stdout (or `--output` file). Works offline — no CrewAI dependency needed.

```bash
agentbook generate flows.yaml
agentbook generate flows.yaml --template custom.j2 --output my_flow.py
```

### `agentbook run`

Generate and execute in one step.

```bash
agentbook run flows.yaml
agentbook run flows.yaml --verbose    # preview generated code before execution
agentbook run flows.yaml --template custom.j2
```

## flows.yaml Format

| Field | Required | Description |
|-------|----------|-------------|
| `name` | Yes | Flow name (used as Python class name) |
| `mode` | No | `sequential` (default) or `parallel` |
| `state` | No | Initial state key-value pairs |
| `tasks` | Yes | List of task definitions |

### Task Fields

| Field | Required | Description |
|-------|----------|-------------|
| `name` | Yes | Task name (used as Python method name) |
| `agent` | Yes | Agent identifier (must match `config/agents.yaml`) |
| `prompt` | Yes | Natural language instruction for the agent |
| `src` | No | Input file path (`{{ playbook_dir }}` supported) |
| `dest` | No | Output file path (`{{ playbook_dir }}` supported) |
| `params` | No | Additional key-value parameters for the agent |

## Template Variables

- `{{ playbook_dir }}` — resolves to the directory containing `flows.yaml`

## Architecture

```
flows.yaml  ──►  Jinja2 render  ──►  YAML parse  ──►  Validate
                                                          │
                                                    Template engine
                                                          │
                                                ┌─────────┴────────┐
                                           generate              run
                                                │                  │
                                     CrewAI Flow Python      Execute Flow
                                          (.py file)       via crewai runtime
```

AgentBook generates a `Flow[dict]` class using `@start()` / `@listen()` decorators — the recommended production architecture from CrewAI.

## Agent Resolution

Agents are NOT defined in `flows.yaml`. They're referenced by identifier and must be defined separately in `config/agents.yaml` following the standard CrewAI pattern:

```yaml
# config/agents.yaml
researcher:
  role: "Senior Researcher"
  goal: "Find and analyze the most relevant information"
  backstory: "Expert researcher with years of experience..."
```

## Development

```bash
git clone https://github.com/your-org/agentbook.git
cd agentbook
git submodule update --init   # pulls lib/crewai source for offline reference
uv venv
uv sync
```

Source code for the latest CrewAI release is vendored as a submodule at `lib/crewai` for offline reference.

## Project Structure

```
src/agentbook/
├── cli/main.py               # CLI entrypoint (Click group)
├── cli/commands/generate.py  # `generate` command
├── cli/commands/run.py       # `run` command
├── core/flow.py              # Flow dataclass
├── core/task.py              # Task dataclass
├── core/parser.py            # YAML parser + Jinja2 renderer
├── core/validator.py         # Schema + dependency validation
├── core/generator.py         # Jinja2 → CrewAI Flow code generator
└── templates/default.j2      # Default Jinja2 template

tests/
└── fixtures/                 # Sample flows.yaml files
```

## License

MIT
