from __future__ import annotations

import os

import click
import yaml

from agentbook.core.generator import generate_code
from agentbook.core.parser import parse_flows_yaml
from agentbook.core.validator import validate_flow, ValidationError


@click.command(help="Generate CrewAI Flow Python code from a flows.yaml file")
@click.argument("flows_yaml", type=click.Path(exists=True, dir_okay=False))
@click.option("--template", type=click.Path(dir_okay=False), default=None, help="Custom Jinja2 template path")
@click.option("--output", "-o", type=click.Path(dir_okay=False), default=None, help="Write generated code to file")
def generate(flows_yaml: str, template: str | None, output: str | None) -> None:
    try:
        flow = parse_flows_yaml(flows_yaml)
        validate_flow(flow)
        code = generate_code(flow, template_name=template)
        if output:
            parent = os.path.dirname(os.path.abspath(output))
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(output, "w") as f:
                f.write(code)
            click.echo(f"Generated code written to {output}")
        else:
            click.echo(code)
    except yaml.YAMLError as e:
        click.echo(f"YAML parse error: {e}", err=True)
        raise SystemExit(2) from e
    except ValidationError as e:
        click.echo(f"Validation error: {e.message}", err=True)
        raise SystemExit(e.code) from e
    except FileNotFoundError as e:
        click.echo(str(e), err=True)
        raise SystemExit(4) from e
