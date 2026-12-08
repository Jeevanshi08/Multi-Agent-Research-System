from ddgs import DDGS
 
 
def search_web(query: str, max_results: int = 5):
    try:
        results = DDGS().text(
            query,
            max_results=max_results
        )
 
        return [
            {
                "title": item.get("title", ""),
                "url": item.get("href", ""),
                "snippet": item.get("body", "")
            }
            for item in results
        ]
    except Exception as exc:
        raise RuntimeError(f"Web search failed: {exc}") from exc
