"""Tools the Researcher can call."""
from urllib.parse import urlparse
from tavily import TavilyClient
from .config import TAVILY_API_KEY, TAVILY_SEARCH_DEPTH, TAVILY_RESULTS_PER_SEARCH

_client = None
TRUSTED = (".gov", ".edu", "arxiv.org", "nature.com", "who.int", "nih.gov", "ieee.org", "acm.org", "oecd.org")
LOW_TRUST = ("reddit.com", "quora.com", "medium.com", "pinterest.com", "facebook.com")


def web_search(query: str, max_results: int = TAVILY_RESULTS_PER_SEARCH) -> tuple[list[dict], int]:
    global _client
    if _client is None:
        _client = TavilyClient(api_key=TAVILY_API_KEY)
    res = _client.search(
        query=query,
        max_results=max_results,
        search_depth=TAVILY_SEARCH_DEPTH,
        include_raw_content=True,
    )
    results = res.get("results", [])
    # Estimate credits: base 1 + per result, depth multiplier
    depth_mult = {"basic": 1, "advanced": 3}[TAVILY_SEARCH_DEPTH]
    credits = 1 + len(results) * depth_mult
    return results, credits


def credibility(url: str, search_score: float = 0.5) -> float:
    """Cheap heuristic: domain reputation blended with the search engine's relevance score."""
    host = urlparse(url).netloc.lower()
    base = 0.5
    if any(t in host for t in TRUSTED):
        base = 0.9
    elif any(t in host for t in LOW_TRUST):
        base = 0.3
    return round(0.7 * base + 0.3 * min(max(search_score, 0), 1), 2)
