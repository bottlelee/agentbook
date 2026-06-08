# CLI Interface Contract

## Overview

The `agentbook` CLI exposes two commands: `run` and `generate`, plus standard
`--help` and `--version` flags.

---

## Global Flags

| Flag | Type | Description |
|------|------|-------------|
| `--help` | `--help` | Print help message and exit |
| `--version` | `--version` | Print version number and exit |

---

## Command: `agentbook run`

Convert a `flows.yaml` to a CrewAI Flow Python class and execute it.

**Usage**:

```bash
agentbook run <flows.yaml> [--template PATH] [--verbose]
```

**Arguments**:

| Argument | Required | Description |
|----------|----------|-------------|
| `flows.yaml` | Yes | Path to the workflow definition file |

**Options**:

| Flag | Type | Default | Description |
|------|------|---------|-------------|
| `--template` | `PATH` | Built-in `default.j2` | Path to custom Jinja2 template |
| `--verbose` | flag | `False` | Print generated code before execution |

**Exit Codes**:

| Code | Condition |
|------|-----------|
| `0` | Flow generated and executed successfully |
| `1` | Input file not found or unreadable |
| `2` | YAML parse error (includes line number in stderr) |
| `3` | Schema validation failure (missing required fields) |
| `4` | Jinja2 rendering error |
| `5` | CrewAI execution error |

---

## Command: `agentbook generate`

Convert a `flows.yaml` to CrewAI Flow Python code and print to stdout.

**Usage**:

```bash
agentbook generate <flows.yaml> [--template PATH] [--output FILE]
```

**Arguments**:

| Argument | Required | Description |
|----------|----------|-------------|
| `flows.yaml` | Yes | Path to the workflow definition file |

**Options**:

| Flag | Type | Default | Description |
|------|------|---------|-------------|
| `--template` | `PATH` | Built-in `default.j2` | Path to custom Jinja2 template |
| `--output` | `FILE` | stdout | Write generated code to file instead of stdout |

**Exit Codes**:

| Code | Condition |
|------|-----------|
| `0` | Code generated successfully |
| `1` | Input file not found or unreadable |
| `2` | YAML parse error |
| `3` | Schema validation failure |
| `4` | Jinja2 rendering error |

---

## Output Contract (`generate` / `run --verbose`)

The generated Python code MUST:

1. Be valid Python 3.10+ syntax
2. Contain a class inheriting from `crewai.flow.Flow`
3. Use `@start()` on the first task method
4. Use `@listen(PreviousTask.method_name)` on subsequent sequential tasks
5. Read `src` file content (if present) before passing to the agent
6. Write agent result to `dest` file (if present) after execution
7. Include a `if __name__ == "__main__":` block that calls `flow.kickoff()`
8. NOT require any additional imports beyond standard library + crewai + PyYAML
