from __future__ import annotations

from pathlib import Path

import yaml

from agentbook.core.llm_config import LLMConfig


def parse_llms_yaml(path: str | Path) -> list[LLMConfig]:
    with open(path) as f:
        data = yaml.safe_load(f)

    if not isinstance(data, dict):
        raise ValueError("Top-level YAML structure must be a mapping with a 'llms' key")

    entries = data.get("llms")
    if entries is None:
        raise ValueError("Missing required 'llms' key in YAML")

    if not isinstance(entries, list):
        raise ValueError("'llms' must be a list of LLM configuration entries")

    configs: list[LLMConfig] = []
    for i, entry in enumerate(entries):
        if not isinstance(entry, dict):
            raise ValueError(f"Entry at index {i} must be a mapping, got {type(entry).__name__}")
        configs.append(LLMConfig(**entry))

    return configs
