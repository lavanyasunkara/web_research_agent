from crewai import Task
from crewai_agents.research_agent import research_agent


research_task = Task(
        description=(
            """Conduct thorough web research on: {topic}

    Focus on:
    1) Key concepts and definitions
    2) Recent developments / latest updates (prioritize last 6–12 months when relevant)
    3) Important features, capabilities, or changes
    4) Notable examples / use-cases
    5) Any limitations, controversies, or gotchas

    Instructions:
    - Use the `web_search` tool to gather information.
    - Prefer 3–5 high-quality sources.
    - Extract only the most relevant details.
    - Return your findings in a structured format with clear headings.
    - At the end, include a "Sources" section with URLs."""
        ),
        expected_output=(
            """A structured research brief with headings:
    - Overview
    - Key Points
    - Recent Updates
    - Examples / Use-cases
    - Limitations / Notes
    - Sources (list of URLs)

    Include specific facts where possible, and ensure sources are included."""
        ),
        agent=research_agent,
    )