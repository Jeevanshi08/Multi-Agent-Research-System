from app.core.llm import ask_ai
 
def validate_research(query: str, analysis: str) -> str:
    return ask_ai(
        "You are a critical research reviewer. Identify unsupported claims, "
        "missing evidence, contradictions and limitations.",
        f"Research question: {query}\nAnalysis:\n{analysis}"
    )
