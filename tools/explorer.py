import os
import requests
from dotenv import load_dotenv
from crewai.tools import tool

load_dotenv()

class WebSearchError(Exception):
    pass

@tool("web_search")
def web_search(query: str, k: int = 3) -> str:
    """
    Search the web (Serper) and return top results as compact text with URLs.
    Use for real-world or up-to-date info.
    """
    api_key = os.getenv("SERPER_API_KEY")
    if not api_key:
        raise WebSearchError("SERPER_API_KEY not found in .env")

    url = "https://google.serper.dev/search"
    headers = {"X-API-KEY": api_key, "Content-Type": "application/json"}
    payload = {"q": query, "num": k}

    try:
        resp = requests.post(url, headers=headers, json=payload, timeout=20)
        resp.raise_for_status()
    except requests.RequestException as e:
        raise WebSearchError(f"HTTP error during web search: {e}")

    data = resp.json()
    organic = (data.get("organic") or [])[:k]
    if not organic:
        return "No relevant results found."

    lines = []
    for i, item in enumerate(organic, start=1):
        title = item.get("title", "").strip()
        link = item.get("link", "").strip()
        snippet = (item.get("snippet", "") or "").strip()
        snippet = snippet[:240]  # trim to reduce tokens
        lines.append(f"{i}. {title}\n{link}\n{snippet}")

    return "\n\n".join(lines)
