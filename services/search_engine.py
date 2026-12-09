from tavily import TavilyClient
from config import Config

def _get_tavily_client() -> TavilyClient:
    if not Config.TAVILY_API_KEY:
        raise ValueError("TAVILY_API_KEY belum diatur pada berkas .env.")
    return TavilyClient(api_key=Config.TAVILY_API_KEY)

def search_trusted_media(keywords: list[str]) -> list[dict]:
    if not keywords:
        return []

    client = _get_tavily_client()
    evidence_results = []
    seen_urls = set()

    for query in keywords[:2]:
        response = client.search(
            query=query,
            search_depth="advanced",
            include_domains=Config.TRUSTED_DOMAINS,
            max_results=3,
        )
        for item in response.get("results", []):
            url = item.get("url")
            if url and url not in seen_urls:
                seen_urls.add(url)
                evidence_results.append({
                    "title": item.get("title", ""),
                    "url": url,
                    "content": item.get("content", ""),
                })

    return evidence_results