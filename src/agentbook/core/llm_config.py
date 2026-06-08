from __future__ import annotations

from dataclasses import dataclass, field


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
    stream: bool = False
