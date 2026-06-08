from __future__ import annotations

import os
import sys
import tempfile

import click
import yaml

from agentbook.core.generator import generate_code
from agentbook.core.parser import parse_flows_yaml
from agentbook.core.validator import validate_flow, ValidationError


@click.command(help="Generate and execute a CrewAI Flow from a flows.yaml file")
@click.argument("flows_yaml", type=click.Path(exists=True, dir_okay=False))
@click.option("--template", type=click.Path(dir_okay=False), default=None, help="Custom Jinja2 template path")
@click.option("--verbose", is_flag=True, default=False, help="Print generated code before execution")
def run(flows_yaml: str, template: str | None, verbose: bool) -> None:
    try:
        flow = parse_flows_yaml(flows_yaml)
        validate_flow(flow)
        code = generate_code(flow, template_name=template)

        if verbose:
            click.echo("--- Generated Flow Code ---", err=True)
            click.echo(code, err=True)
            click.echo("---", err=True)

        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".py", delete=False, prefix="agentbook_"
        ) as f:
            f.write(code)
            tmp_path = f.name

        try:
            sys.path.insert(0, os.getcwd())
            exec_globals: dict = {}
            exec(compile(open(tmp_path).read(), tmp_path, "exec"), exec_globals)
        finally:
            os.unlink(tmp_path)
    except yaml.YAMLError as e:
        click.echo(f"YAML parse error: {e}", err=True)
        raise SystemExit(2) from e
    except ValidationError as e:
        click.echo(f"Validation error: {e.message}", err=True)
        raise SystemExit(e.code) from e
    except FileNotFoundError as e:
        click.echo(str(e), err=True)
        raise SystemExit(4) from e
