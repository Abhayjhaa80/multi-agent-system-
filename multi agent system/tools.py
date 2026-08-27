from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os 
from dotenv import load_dotenv
from rich import print
load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query: str) -> str:
    """Search the web for decent and reliable information on a topic."""
    
    results = tavily.search(
        query=query,
        max_results=5
    )

#     return str(results)

# print(web_search.invoke("what are the recent news of war "))
    out = []

    for result in results["results"]:
        out.append(
            f"Title: {result['title']}\n"
            f"URL: {result['url']}\n"
            f"Snippet: {result.get('content', '')}\n"
        )

    return "\n----\n".join(out)


# print(web_search.invoke("What are the recent news about war?"))

@tool
def scrape_url(url: str) -> str:
    """Scrape and return clean text content from a given URL for deeper reading."""
    try:
        resp = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(resp.content, "html.parser")
        for tag in soup(["script", "style", "footer", "nav"]):           
            tag.decompose()
            return soup.get_text(separator="\n", strip=True) [:3000]
    except Exception as e:
     return f"Error scraping URL: {e}"


print(scrape_url.invoke("https://www.bbc.com/news/world-66707217"))  