from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from agentbook.core.task import Task


@dataclass
class Flow:
    name: str
    mode: str = "sequential"
    state: dict[str, Any] = field(default_factory=dict)
    tasks: list[Task] = field(default_factory=list)
