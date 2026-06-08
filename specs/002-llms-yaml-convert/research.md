# Research: LLM YAML to Python Converter

## Decision: CrewAI LLM Class Constructor Parameters

**Decision**: Map YAML fields directly to `LLM()` constructor keyword arguments.

**Rationale**: The CrewAI `LLM` class (at `crewai/llm.py:339`) accepts `model` as a positional argument and supports all standard LLM parameters as keyword arguments through Pydantic model fields.

**Parameters discovered** (from `BaseLLM` at `crewai/llms/base_llm.py:129` and `LLM` at `crewai/llm.py:314`):

| YAML field | LLM constructor param | Type |
|---|---|---|
| `model` | positional arg (or `model=`) | `str` (required) |
| `temperature` | `temperature=` | `float \| None` |
| `provider` | `provider=` | `str` (default `"openai"`) |
| `api_key` | `api_key=` | `str \| None` |
| `base_url` | `base_url=` | `str \| None` |
| `max_tokens` | `max_tokens=` | `int \| float \| None` |
| `top_p` | `top_p=` | `float \| None` |
| `timeout` | `timeout=` | `float \| int \| None` |
| `seed` | `seed=` | `int \| None` |
| `presence_penalty` | `presence_penalty=` | `float \| None` |
| `frequency_penalty` | `frequency_penalty=` | `float \| None` |
| `api_base` | `api_base=` | `str \| None` |
| `api_version` | `api_version=` | `str \| None` |
| `reasoning_effort` | `reasoning_effort=` | `Literal["none", "low", "medium", "high"] \| None` |
| `stop` | `stop=` | `list[str]` |
| `stream` | `stream=` | `bool` |

**Alternatives considered**:
- Using `additional_params` dict for all params — rejected because direct kwargs are cleaner, type-safe, and self-documenting
- Using LiteLLM string format (`openai/gpt-4o`) exclusively without `provider` field — rejected because the LLM factory already auto-detects provider from model name prefixes

## Decision: YAML Field Naming

**Decision**: YAML keys match the LLM constructor keyword argument names (snake_case).

**Rationale**: Direct 1:1 mapping with no translation layer reduces cognitive overhead and maintenance burden. Users familiar with CrewAI's Python API will recognize the field names.

## Decision: Template Strategy

**Decision**: Use a dedicated `llm_default.j2` Jinja2 template alongside the existing `default.j2`, with a common generator dispatch.

**Rationale**: The LLM output format is fundamentally different from the Flow format (LLM instances vs Flow classes). A separate template keeps each template focused and testable. The generator's `generate_code()` function will accept a `template_type` parameter to select the appropriate built-in template.

**Alternatives considered**:
- Single template with conditionals — rejected (complexity, harder to test, harder to maintain)
- Purely string-based generation without Jinja2 — rejected (inconsistent with existing architecture)

## Decision: CLI Command Naming

**Decision**: `agentbook llm <path>` — a dedicated subcommand.

**Rationale**: Separate semantic concern from `run`/`generate` (which are about Flow execution vs codegen). Using `generate --type llm` would overload the existing `generate` command. A dedicated `llm` command is discoverable and unambiguous.

## Decision: Validation Approach

**Decision**: Validate that `model` field is present and non-empty for each entry. Warn on unknown fields but allow generation to proceed.

**Rationale**: Strict validation of all fields would require duplicating CrewAI's validation logic. The LLM() constructor itself will catch parameter errors at import time. Unknown keys warrant a warning (catches typos) but shouldn't block generation (forward compatibility with future LLM parameters).
