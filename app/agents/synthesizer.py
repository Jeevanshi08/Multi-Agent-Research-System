from app.core.llm import ask_ai
 
def synthesize_report(query: str, plan: str, findings: list,
                      analysis: str, review: str) -> str:
    return ask_ai(
        "You are a professional research report writer. "
        "Produce a clear report with executive summary, key findings, "
        "limitations and conclusion. Never fabricate citations.",
        f"Question: {query}\nPlan: {plan}\nFindings: {findings}"
        f"\nAnalysis: {analysis}\nReviewer feedback: {review}"
    )
