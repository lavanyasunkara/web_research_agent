from crewai import Task
from crewai_agents.summarizer_agent import summarizer_agent

summarize_task = Task(
    description=(
            """You will be given raw research notes about: {topic}

    Your job:
    - Produce a clean, concise summary suitable for a user.
    - Keep it accurate and grounded ONLY in the provided research notes.
    - Do not invent facts.

    Output requirements:
    - 1 short paragraph summary
    - 5–8 bullet points of key takeaways
    - "Sources" section (URLs copied from research notes)"""
        ),
        expected_output=(
            """A final user-ready summary containing:
    - A short paragraph
    - Bullet list of key takeaways
    - Sources (URLs)"""
        ),
        agent=summarizer_agent,
    )