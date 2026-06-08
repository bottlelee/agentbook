from dataclasses import dataclass, field
from typing import Any


@dataclass
class Task:
    name: str
    agent: str
    prompt: str
    src: str | None = None
    dest: str | None = None
    params: dict[str, Any] = field(default_factory=dict)
