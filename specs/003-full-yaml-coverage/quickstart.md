# Quickstart: Full YAML Coverage for CrewAI

## 1. Define Agents

```yaml
# config/agents.yaml
agents:
  - name: researcher
    role: "Research Specialist"
    goal: "Find comprehensive information on the given topic"
    backstory: "Expert researcher with 10+ years of experience"
    verbose: true
    llm: smart_llm

  - name: writer
    role: "Content Writer"
    goal: "Write clear and engaging content based on research"
    backstory: "Professional writer skilled at explaining complex topics"
    verbose: true
    llm: fast_llm
```

```bash
agentbook agents config/agents.yaml -o src/agents.py
```

## 2. Define Tasks

```yaml
# config/tasks.yaml
tasks:
  - name: research_task
    description: "Research the topic and gather key facts"
    expected_output: "A structured summary with key findings"
    agent: researcher

  - name: write_report
    description: "Write a comprehensive report based on research"
    expected_output: "A well-structured report"
    agent: writer
    context:
      - research_task
```

```bash
agentbook tasks config/tasks.yaml -o src/tasks.py
```

## 3. Define and Generate Crew

```yaml
# crew.yaml
crew:
  name: ResearchCrew
  process: sequential
  verbose: true
  agents:
    - researcher
    - writer
  tasks:
    - research_task
    - write_report
```

```bash
# Generate just the crew.py
agentbook setup crew.yaml -o src/crew.py

# Or generate everything at once
agentbook setup crew.yaml --with-configs -o src/
```

## 4. Full Pipeline (All-at-Once)

```bash
# Setup LLMs
agentbook llm config/llms.yaml -o src/llms.py

# Setup agents, tasks, and crew in one go
agentbook setup crew.yaml --with-configs -o src/

# Run the crew
python -c "from src.crew import ResearchCrew; ResearchCrew().crew().kickoff()"
```

## Example Output (crew.py)

```python
"""Auto-generated crew from ResearchCrew — AgentBook CLI."""
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task


@CrewBase
class ResearchCrew:
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def researcher(self) -> Agent:
        return Agent(
            role="Research Specialist",
            goal="Find comprehensive information on the given topic",
            backstory="Expert researcher with 10+ years of experience",
            verbose=True,
        )

    @agent
    def writer(self) -> Agent:
        return Agent(
            role="Content Writer",
            goal="Write clear and engaging content based on research",
            backstory="Professional writer skilled at explaining complex topics",
            verbose=True,
        )

    @task
    def research_task(self) -> Task:
        return Task(
            name="research_task",
            description="Research the topic and gather key facts",
            expected_output="A structured summary with key findings",
            agent=self.researcher(),
        )

    @task
    def write_report(self) -> Task:
        return Task(
            name="write_report",
            description="Write a comprehensive report based on research",
            expected_output="A well-structured report",
            agent=self.writer(),
            context=[self.research_task()],
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
```
