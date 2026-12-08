from app.tools.web_search import search_web
 
def conduct_research(tasks: list[str]):
    collected = []
    seen_urls = set()
 
    for task in tasks:
        results = search_web(task, max_results=3)
 
        for item in results:
            url = item.get("url")
 
            if url and url not in seen_urls:
                seen_urls.add(url)
                collected.append({
                    **item,
                    "research_task": task
                })
 
    return collected
