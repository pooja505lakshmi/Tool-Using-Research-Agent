
import requests
from config import TAVILY_API_KEY


def search_web(query: str):
    """
    Search the internet using the Tavily API.
    """

    url = "https://api.tavily.com/search"

    payload = {
        "api_key": TAVILY_API_KEY,
        "query": query,
        "search_depth": "basic",
        "max_results": 3
    }

    try:
        response = requests.post(
            url,
            json=payload,
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        results = []

        for item in data.get("results", []):
            results.append({
                "title": item.get("title", ""),
                "url": item.get("url", ""),
                "content": item.get("content", "")[:1000]
            })

        return results

    except requests.exceptions.RequestException as error:
        return {"error": f"Search failed: {error}"}
