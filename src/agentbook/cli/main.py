from __future__ import annotations

import click

from agentbook.cli.commands.generate import generate
from agentbook.cli.commands.llm import llm
from agentbook.cli.commands.run import run


EPILOG = """
flows.yaml format:
  name: <flow_name>           # Required: valid Python identifier (used as class name)
  mode: sequential|parallel   # Optional: default "sequential"
  tasks:                      # Required: list of task definitions
    - name: <task_name>       #   Required: valid Python method identifier
      agent: <agent_id>       #   Required: references config/agents.yaml
      prompt: <instruction>   #   Required: natural language task description
      src: <input_file>       #   Optional: input file path (supports {{ playbook_dir }})
      dest: <output_file>     #   Optional: output file path (supports {{ playbook_dir }})
      params: <key: value>    #   Optional: additional agent parameters

Template variables:
  {{ playbook_dir }}  Resolves to the directory containing flows.yaml
"""


@click.group(
    help="AgentBook: YAML-driven CrewAI Flow generator. Define workflows in flows.yaml, run with `agentbook run`.",
    epilog=EPILOG,
)
@click.version_option(version="0.1.0", prog_name="agentbook")
def cli() -> None:
    pass


cli.add_command(run)
cli.add_command(generate)
cli.add_command(llm)

if __name__ == "__main__":
    cli()
