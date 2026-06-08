# Data Model: LLM Configuration

## LLMConfig

A single LLM configuration entry parsed from `config/llms.yaml`.

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| `name` | `str` | Yes | — | Python-safe identifier for the LLM constant (e.g., `fast_llm`, `gpt4o`) |
| `model` | `str` | Yes | — | Model identifier (e.g., `gpt-4o`, `claude-sonnet-4-20250514`, `gemini/gemini-2.5-flash`) |
| `provider` | `str` | No | `"openai"` | Provider name (openai, anthropic, gemini, azure, bedrock, ollama, etc.) |
| `temperature` | `float` | No | `None` | Sampling temperature |
| `max_tokens` | `int` | No | `None` | Maximum tokens to generate |
| `top_p` | `float` | No | `None` | Nucleus sampling parameter |
| `timeout` | `float` | No | `None` | Request timeout in seconds |
| `api_key` | `str` | No | `None` | API key (recommended: use `$ENV_VAR` syntax to reference env vars) |
| `base_url` | `str` | No | `None` | Custom API base URL |
| `api_base` | `str` | No | `None` | Alternative to base_url for some providers |
| `api_version` | `str` | No | `None` | API version string (e.g., for Azure) |
| `seed` | `int` | No | `None` | Random seed for deterministic output |
| `presence_penalty` | `float` | No | `None` | Presence penalty |
| `frequency_penalty` | `float` | No | `None` | Frequency penalty |
| `stop` | `list[str]` | No | `[]` | Stop sequences |
| `reasoning_effort` | `str` | No | `None` | Reasoning effort: "none", "low", "medium", "high" |
| `stream` | `bool` | No | `False` | Enable streaming |

### Validation Rules

- `name` must be a valid Python identifier (`^[a-zA-Z_][a-zA-Z0-9_]*$`) — validated before generation
- `model` must be non-empty string — validated before generation
- Unknown keys generate a warning but don't block generation (forward compatibility)

## LLMConfigCollection

The top-level YAML structure containing multiple LLMConfig entries.

```yaml
# config/llms.yaml
llms:
  - name: fast_llm
    model: gpt-4o-mini
    temperature: 0.3
    provider: openai

  - name: smart_llm
    model: claude-sonnet-4-20250514
    temperature: 0.7
    provider: anthropic

  - name: local_llm
    model: llama3.2
    provider: ollama
    base_url: http://localhost:11434
```

### Dataclass Representations (Python)

```python
@dataclass
class LLMConfig:
    name: str
    model: str
    provider: str = "openai"
    temperature: float | None = None
    max_tokens: int | None = None
    top_p: float | None = None
    timeout: float | None = None
    api_key: str | None = None
    base_url: str | None = None
    api_base: str | None = None
    api_version: str | None = None
    seed: int | None = None
    presence_penalty: float | None = None
    frequency_penalty: float | None = None
    stop: list[str] | None = None
    reasoning_effort: str | None = None
    stream: bool | None = None
```

### Generated Python Output

```python
"""Auto-generated LLM configurations — AgentBook CLI."""
from crewai import LLM

fast_llm = LLM(
    model="gpt-4o-mini",
    temperature=0.3,
    provider="openai",
)

smart_llm = LLM(
    model="claude-sonnet-4-20250514",
    temperature=0.7,
    provider="anthropic",
)

local_llm = LLM(
    model="llama3.2",
    provider="ollama",
    base_url="http://localhost:11434",
)
```
