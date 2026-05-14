import json
from langchain_tavily import TavilySearch
from dotenv import load_dotenv

load_dotenv()

web_search = TavilySearch(
    name="web_search",
    max_results=5,
)

if __name__ == "__main__":
    print(json.dumps(web_search.invoke("欧国联决赛"), ensure_ascii=False, indent=4))