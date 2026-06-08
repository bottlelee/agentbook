from __future__ import annotations

import re
import sys

from agentbook.core.flow import Flow
from agentbook.core.task import Task


class ValidationError(Exception):
    def __init__(self, message: str, code: int = 3) -> None:
        self.message = message
        self.code = code
        super().__init__(message)


PY_IDENTIFIER = re.compile(r"^[a-zA-Z_][a-zA-Z0-9_]*$")


def validate_flow(flow: Flow, known_agents: set[str] | None = None) -> None:
    if not flow.name or not PY_IDENTIFIER.match(flow.name):
        raise ValidationError(
            f"Flow name must be a valid Python identifier, got: {flow.name!r}"
        )
    if flow.mode not in ("sequential", "parallel"):
        raise ValidationError(f"Flow mode must be 'sequential' or 'parallel', got: {flow.mode!r}")
    if not flow.tasks:
        raise ValidationError("Flow must have at least one task")

    produced: set[str] = set()
    for task in flow.tasks:
        validate_task(task, known_agents)
        if task.src and task.src not in produced:
            raise ValidationError(
                f"Task {task.name!r} expects src {task.src!r} but no prior task produces it. "
                "Ensure a previous task's dest matches this path."
            )
        if task.dest:
            produced.add(task.dest)


def validate_task(task: Task, known_agents: set[str] | None = None) -> None:
    if not task.name or not PY_IDENTIFIER.match(task.name):
        raise ValidationError(
            f"Task name must be a valid Python identifier, got: {task.name!r}"
        )
    if not task.agent:
        raise ValidationError(f"Task {task.name!r} must specify an agent")
    if known_agents is not None and task.agent not in known_agents:
        raise ValidationError(f"Unresolved agent: {task.agent!r} — not found in config/agents.yaml")
    if not task.prompt:
        raise ValidationError(f"Task {task.name!r} must specify a prompt")
