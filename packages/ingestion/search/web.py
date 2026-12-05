import requests
from packages.core.config import settings

API_URL = "https://api.langsearch.com/v1/web-search"


def search_web(query: str, limit: int = 10) -> list[dict]:
    """Keyword search across the web via LangSearch."""
    response = requests.post(
        API_URL,
        headers={
            "Authorization": f"Bearer {settings.web_search_key}",
            "Content-Type": "application/json",
        },
        json={"query": query, "count": limit},
    )
    response.raise_for_status()
    return response.json()["data"]["webPages"]["value"]
