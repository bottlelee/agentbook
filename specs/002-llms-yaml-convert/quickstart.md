# Quickstart: LLM YAML to Python Converter

## Usage

### 1. Create `config/llms.yaml`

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
```

### 2. Generate Python

```bash
# Print to stdout
agentbook llm config/llms.yaml

# Write to file
agentbook llm config/llms.yaml -o src/llms.py

# Use custom template
agentbook llm config/llms.yaml --template my_template.j2

# Generate module with exports
agentbook llm config/llms.yaml --module -o src/llms.py
```

### 3. Import in your project

```python
from src.llms import fast_llm, smart_llm
```

### Example output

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
```
