from __future__ import annotations

import os
from pathlib import Path

import yaml
from jinja2 import Template

from agentbook.core.flow import Flow
from agentbook.core.task import Task


def render_template(text: str, context: dict[str, object]) -> str:
    return Template(text).render(context)


def parse_flows_yaml(path: str | os.PathLike) -> Flow:
    path = Path(path)
    playbook_dir = path.parent.resolve()

    raw = path.read_text()
    rendered = render_template(raw, {"playbook_dir": str(playbook_dir)})
    data = yaml.safe_load(rendered)

    if not isinstance(data, dict):
        raise ValueError("flows.yaml must contain a top-level mapping")

    tasks = []
    for t in data.get("tasks", []):
        task = Task(
            name=t["name"],
            agent=t["agent"],
            prompt=render_template(t["prompt"], {"playbook_dir": str(playbook_dir)}),
            src=render_template(t["src"], {"playbook_dir": str(playbook_dir)}) if t.get("src") else None,
            dest=render_template(t["dest"], {"playbook_dir": str(playbook_dir)}) if t.get("dest") else None,
            params=t.get("params", {}),
        )
        tasks.append(task)

    return Flow(
        name=data.get("name", "agentbook_flow"),
        mode=data.get("mode", "sequential"),
        state=data.get("state", {}),
        tasks=tasks,
    )
