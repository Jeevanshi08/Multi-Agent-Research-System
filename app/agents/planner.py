from app.core.llm import ask_ai
 
def plan_research(query: str) -> list[str]:
    result = ask_ai(
        "You are a research planning agent. "
        "Create exactly 4 independent, focused research tasks. "
        "Return only a numbered list, one task per line.",
        f"Research question: {query}"
    )
 
    tasks = [
        line.lstrip("0123456789.-) ").strip()
        for line in result.splitlines()
        if line.strip()
    ]
 
    if not tasks:
        return [query]
 
    return tasks[:4]
