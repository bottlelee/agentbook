from __future__ import annotations

import ast
import os
from pathlib import Path
from typing import Protocol

from jinja2 import Environment, FileSystemLoader, Template

from agentbook.core.flow import Flow


class TemplateLoader(Protocol):
    def load(self, name: str) -> Template:
        ...


class BuiltinTemplateLoader:
    def __init__(self) -> None:
        templates_dir = Path(__file__).parent.parent / "templates"
        self.env = Environment(
            loader=FileSystemLoader(str(templates_dir)),
            autoescape=False,
        )

    def load(self, name: str = "default.j2") -> Template:
        return self.env.get_template(name)


class CustomTemplateLoader:
    def __init__(self, template_path: str | os.PathLike) -> None:
        p = Path(template_path).resolve()
        if not p.exists():
            raise FileNotFoundError(f"Template not found: {p}")
        self.template = Template(p.read_text())

    def load(self, name: str = "default.j2") -> Template:
        return self.template


def generate_code(flow: Flow, template_name: str | None = None) -> str:
    loader: TemplateLoader
    if template_name:
        loader = CustomTemplateLoader(template_name)
    else:
        loader = BuiltinTemplateLoader()

    template = loader.load()
    code = template.render(flow=flow, tasks=flow.tasks)

    ast.parse(code)

    return code
