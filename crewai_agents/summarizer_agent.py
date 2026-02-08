from crewai import Agent ,LLM
from tools.explorer import web_search
from dotenv import load_dotenv
# -------------------------
# Research Agent
# -------------------------
load_dotenv()
llm = LLM(model="groq/llama-3.3-70b-versatile", temperature=0,max_tokens=300)


# Summarizer Agent

summarizer_agent = Agent(
    role="Summarizer Agent",
    goal=(
        "Transform raw research findings into a clear, concise, and user-friendly summary."
    ),
    backstory=(
        "You are a professional technical writer who specializes in simplifying complex "
        "information. You take structured research notes and convert them into "
        "easy-to-understand summaries without losing important details. "
        "You never introduce new facts and only rely on the provided research."
    ),
    verbose=True,
    allow_delegation=False,
    llm=llm,
    tools=[web_search]
)
