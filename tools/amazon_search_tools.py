import os
import requests
import logging
from langchain.tools import tool

@tool("Search Amazon products")
def search_amazon(query: str, amazon_domain: str = "amazon.com") -> str:
    """Search for products on Amazon. Pass query and amazon_domain (e.g. amazon.com, amazon.co.uk)."""
    api_key = os.environ.get("SERPAPI_API_KEY")
    if not api_key:
        return "Error: SERPAPI_API_KEY not set"

    params = {
        "engine": "amazon",
        "k": query,
        "amazon_domain": amazon_domain,
        "api_key": api_key,
    }

    logging.info("Calling SerpApi...")
    response = requests.get("https://serpapi.com/search", params=params, timeout=15)
    data = response.json()
    products = data.get("organic_results", [])

    lines = [f"Amazon ({amazon_domain}) - Top results:\n"]
    for i, p in enumerate(products[:5], 1):
        title = p.get("title", "N/A")
        price = p.get("price", "N/A")
        lines.append(f"{i}. {title} | {price}")
    return "\n".join(lines)