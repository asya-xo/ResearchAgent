import requests
import time
from typing import List, Dict

def search_papers(query: str) -> List[Dict]:
    """
    Search for research papers using the OpenAlex API.
    Returns a list of papers with title, authors, year, citations, and URL.
    """
    time.sleep(1)
    
    url = "https://api.openalex.org/works"
    params = {
        "search": query,
        "per-page": 10,
        "select": "title,authorships,publication_year,cited_by_count,abstract_inverted_index,doi,id"
    }

    response = requests.get(url, params=params, headers={"User-Agent": "ResearchAgent/1.0"})
    
    if response.status_code != 200:
        return [{"error": f"API request failed with status {response.status_code}"}]

    data = response.json()
    papers = []

    for paper in data.get("results", []):
        authors = [a["author"]["display_name"] for a in paper.get("authorships", []) if a.get("author")]
        doi = paper.get("doi", "")
        url_link = doi if doi else paper.get("id", "")
        
        papers.append({
            "title": paper.get("title", "Unknown"),
            "authors": authors,
            "year": paper.get("publication_year", "Unknown"),
            "citation_count": paper.get("cited_by_count", 0),
            "url": url_link,
            "citation_source": "OpenAlex"
        })

    return papers