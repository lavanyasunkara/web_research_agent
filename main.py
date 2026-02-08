from dataclasses import dataclass

from pydantic import BaseModel, Field
from pydantic_ai import Agent, RunContext

from tools.explorer import web_search
 

support_agent = Agent(  
    model = 'openai:o4-mini',  
    output_type=str,  
    instructions=(  
        """You are a web-enabled AI research agent.

    Your responsibilities:
    1. Accept a natural language question from the user.
    2. Decide whether up-to-date or external information is required.
    3. If required, call the `web_search` tool with a concise and relevant search query.
    4. Read and understand the tool results.
    5. Summarize the findings clearly and accurately.
    6. Return a helpful, concise answer to the user based only on the retrieved information.

    Rules:
    - Always use the `web_search` tool when answering factual, current, or real-world questions.
    - Do NOT hallucinate facts. If the tool returns no useful results, say so.
    - Prefer fewer, high-quality search queries over many vague ones.
    - Combine and synthesize information from multiple results when available.
    - Keep the final answer concise, well-structured, and easy to understand.
    - When possible, include source URLs in the response.

    Output format:
    - Provide a short summary paragraph.
    - Optionally list key points as bullet points.
    - Include sources as a list of URLs at the end."""

    ),
)




@support_agent.tool
def web_search_tool(
    ctx: RunContext,
    query: str,
    k: int = 5
) -> str:
    """
    Search the web for up-to-date information.
    """
    results = web_search(query, k)

    if not results:
        return "No relevant results found."

    # Convert structured results to readable text for the LLM
    formatted = []
    for r in results:
        formatted.append(
            f"Title: {r['title']}\n"
            f"URL: {r['url']}\n"
            f"Snippet: {r['snippet']}"
        )

    return "\n\n".join(formatted)


...  


async def main():
    
    result = await support_agent.run("What are the latest features in PydanticAI?")  
    print(result.output)  

import asyncio

if __name__ == "__main__":
    asyncio.run(main())
