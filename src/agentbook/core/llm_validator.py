from __future__ import annotations

import re
import sys

from agentbook.core.llm_config import LLMConfig

VALID_IDENTIFIER = re.compile(r"^[a-zA-Z_][a-zA-Z0-9_]*$")

KNOWN_FIELDS = {
    "name",
    "model",
    "provider",
    "temperature",
    "max_tokens",
    "top_p",
    "timeout",
    "api_key",
    "base_url",
    "api_base",
    "api_version",
    "seed",
    "presence_penalty",
    "frequency_penalty",
    "stop",
    "reasoning_effort",
    "stream",
}


def validate_llms_config(configs: list[LLMConfig]) -> None:
    for cfg in configs:
        if not cfg.name or not isinstance(cfg.name, str):
            raise ValueError(f"LLM config entry has invalid or missing 'name': {cfg.name!r}")
        if not VALID_IDENTIFIER.match(cfg.name):
            raise ValueError(
                f"LLM config name {cfg.name!r} is not a valid Python identifier"
            )
        if not cfg.model or not isinstance(cfg.model, str):
            raise ValueError(f"LLM config {cfg.name!r} has invalid or missing 'model'")


def warn_unknown_fields(entries: list[dict]) -> None:
    for i, entry in enumerate(entries):
        unknown = set(entry.keys()) - KNOWN_FIELDS
        if unknown:
            name = entry.get("name", f"index {i}")
            print(
                f"Warning: LLM config {name!r} has unknown field(s): {', '.join(sorted(unknown))}",
                file=sys.stderr,
            )
