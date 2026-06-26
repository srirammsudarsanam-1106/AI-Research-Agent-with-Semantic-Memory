import os
import requests
from dotenv import load_dotenv

load_dotenv()

SERPER_API_KEY = os.getenv("SERPER_API_KEY")


def search_web(query: str) -> str:
    """
    Search the web using Serper API and return combined snippets.
    """

    url = "https://google.serper.dev/search"

    payload = {
        "q": query,
        "num": 5
    }

    headers = {
        "X-API-KEY": SERPER_API_KEY,
        "Content-Type": "application/json"
    }

    try:
        print(f"Searching Serper for: {query}")

        response = requests.post(
            url,
            json=payload,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        data = response.json()

        snippets = []

        # Knowledge Graph
        if "knowledgeGraph" in data:
            kg = data["knowledgeGraph"]

            if "title" in kg:
                snippets.append(f"Title: {kg['title']}")

            if "description" in kg:
                snippets.append(kg["description"])

        # Organic Results
        organic = data.get("organic", [])

        if not organic:
            return "No search results found."

        for result in organic:
            title = result.get("title", "")
            snippet = result.get("snippet", "")

            snippets.append(f"{title}\n{snippet}")

        return "\n\n".join(snippets)

    except Exception as e:
        import traceback
        traceback.print_exc()
        return f"Serper search failed: {e}"