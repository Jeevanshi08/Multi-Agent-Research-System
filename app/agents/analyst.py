from app.core.llm import ask_ai
 
def analyse_findings(query: str, findings: list) -> str:
    return ask_ai(
        "You are a research analyst. Analyse evidence carefully. "
        "Distinguish facts from uncertainty. Do not invent sources.",
        f"Question: {query}\nResearch findings:\n{findings}"
    )
