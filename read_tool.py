
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse


def read_webpage(url: str):
    """
    Fetch a webpage and extract its readable text.
    """

    try:
        # Check that the URL is valid
        parsed_url = urlparse(url)

        if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
            return {"error": "Invalid webpage URL."}

        headers = {
            "User-Agent": "Mozilla/5.0 (compatible; ResearchAgent/1.0)"
        }

        # Request the webpage
        response = requests.get(
            url,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        # Convert HTML into readable text
        soup = BeautifulSoup(response.text, "html.parser")

        # Remove unnecessary elements
        for element in soup(["script", "style", "nav", "footer", "header"]):
            element.decompose()

        title = soup.title.get_text(strip=True) if soup.title else "Untitled"

        content = soup.get_text(separator=" ", strip=True)

        # Limit content to avoid overwhelming the AI model
        content = content[:2500]

        return {
            "title": title,
            "url": url,
            "content": content
        }

    except requests.exceptions.RequestException as error:
        return {"error": f"Could not read webpage: {error}"}

    except Exception as error:
        return {"error": f"Unexpected error: {error}"}
s