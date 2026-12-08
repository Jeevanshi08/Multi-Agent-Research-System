from app.agents.planner import plan_research
from app.agents.researcher import conduct_research
from app.agents.analyst import analyse_findings
from app.agents.critic import validate_research
from app.agents.synthesizer import synthesize_report
from app.core.validation import validate_sources
from app.core.logging_config import logger
 
 
def run_research(query: str):
    logger.info("Research started")
 
    plan = plan_research(query)
    logger.info("Research plan generated")
 
    findings = conduct_research(plan)
    findings = validate_sources(findings)
 
    if not findings:
        raise RuntimeError("No valid research sources found")
 
    logger.info("Collected %s valid sources", len(findings))
 
    analysis = analyse_findings(query, findings)
    review = validate_research(query, analysis)
 
    report = synthesize_report(
        query, plan, findings, analysis, review
    )
 
    logger.info("Research completed")
 
    return {
        "query": query,
        "plan": plan,
        "sources": findings,
        "analysis": analysis,
        "review": review,
        "final_report": report,
        "status": "completed"
    }
