from __future__ import annotations

import os

import click
import yaml

from agentbook.core.generator import generate_llm_code
from agentbook.core.llm_parser import parse_llms_yaml
from agentbook.core.llm_validator import validate_llms_config


@click.command(help="Generate CrewAI LLM Python code from a config/llms.yaml file")
@click.argument("llms_yaml", type=click.Path(exists=True, dir_okay=False))
@click.option("--template", type=click.Path(dir_okay=False), default=None, help="Custom Jinja2 template path")
@click.option("--output", "-o", type=click.Path(dir_okay=False), default=None, help="Write generated code to file")
@click.option("--module", is_flag=True, default=False, help="Generate module with named constant exports")
def llm(llms_yaml: str, template: str | None, output: str | None, module: bool) -> None:
    try:
        configs = parse_llms_yaml(llms_yaml)
        validate_llms_config(configs)
        code = generate_llm_code(configs, template_name=template, module=module)
        if output:
            parent = os.path.dirname(os.path.abspath(output))
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(output, "w") as f:
                f.write(code)
            click.echo(f"Generated LLM code written to {output}")
        else:
            click.echo(code)
    except yaml.YAMLError as e:
        click.echo(f"YAML parse error: {e}", err=True)
        raise SystemExit(2) from e
    except ValueError as e:
        click.echo(f"Error: {e}", err=True)
        raise SystemExit(1) from e
    except FileNotFoundError as e:
        click.echo(str(e), err=True)
        raise SystemExit(4) from e
