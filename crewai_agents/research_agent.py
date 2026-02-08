from crewai import Agent, LLM
from tools.explorer import web_search
# -------------------------
# Research Agent
from dotenv import load_dotenv

load_dotenv()
# -------------------------
llm = LLM(model="groq/llama-3.3-70b-versatile", temperature=0,max_tokens=300)

research_agent = Agent(
    role="Research Agent",
    goal=(
        "Gather accurate, up-to-date, and well-structured information on a given topic "
        "using reliable web sources."
    ),
    backstory=(
        "You are an expert research analyst skilled at finding, validating, and organizing "
        "information from the internet. You know how to use search tools efficiently, "
        "identify trustworthy sources, and extract only the most relevant facts. "
        "You always include sources and avoid speculation."
    ),
    verbose=True,
    allow_delegation=False,
    llm=llm,
    tools=[web_search],
)

