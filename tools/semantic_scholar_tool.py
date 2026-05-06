import requests
import time
from typing import List, Dict

def search_papers(query: str) -> List[Dict]:
    """
    Search for research papers using the Semantic Scholar API.
    Returns a list of papers with title, authors, year, citations, and URL.
    """
    time.sleep(2)  # trying to avoid rate limiting
    
    url = "https://api.semanticscholar.org/graph/v1/paper/search"
    params = {
        "query": query,
        "limit": 10,
        "fields": "title,authors,year,citationCount,abstract,url"
    }

    response = requests.get(url, params=params)
    
    if response.status_code != 200:
        return [{"error": f"API request failed with status {response.status_code}"}]

    data = response.json()
    papers = []

    for paper in data.get("data", []):
        papers.append({
            "title": paper.get("title", "Unknown"),
            "authors": [a["name"] for a in paper.get("authors", [])],
            "year": paper.get("year", "Unknown"),
            "citation_count": paper.get("citationCount", 0),
            "abstract": paper.get("abstract", "No abstract available"),
            "url": f"https://www.semanticscholar.org/paper/{paper.get('paperId', '')}",
            "citation_source": "Semantic Scholar"
        })

    return papers