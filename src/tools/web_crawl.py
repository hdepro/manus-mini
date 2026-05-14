import os
from firecrawl import FirecrawlApp
from langchain.tools import tool
from dotenv import load_dotenv

load_dotenv()

@tool
def web_crawl(url: str) -> str:
    """
    Crawl a website and return the markdown content.

    Args:
        url: The URL of the website to crawl.

    Returns:
        The markdown content of the website.
    """
    firecrawl = FirecrawlApp(api_key=os.getenv("FIRECRAWL_API_KEY"))
    response = firecrawl.parse(
        url=url,
        options={"formats": ["markdown"], "onlyMainContent": True}
    )
    return response.get("markdown", "")