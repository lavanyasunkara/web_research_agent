from crewai import Crew
from crewai_agents.research_agent import research_agent
from crewai_agents.summarizer_agent import summarizer_agent
from tasks.research_task import research_task
from tasks.summerizer_task import summarize_task

crew_system = Crew(
    agents = [research_agent, summarizer_agent],
    tasks = [research_task, summarize_task],
    verbose = True,
    auto_run = True,
)

