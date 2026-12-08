# Multi-Agent Research System
 
An AI-powered multi-agent research platform that coordinates specialised agents to gather information, analyse evidence, validate findings and generate structured research reports.
 
## Architecture
 
User Query → Planner Agent → Research Agent → Analysis Agent → Critic Agent → Synthesis Agent → Research Report
 
## Technology Stack
 
- Python
- FastAPI
- Groq LLM API
- OpenAI Python SDK
- DuckDuckGo Search
- Pydantic
- Pytest
 
## Agents
 
1. Planner: Decomposes research questions.
2. Researcher: Gathers web information.
3. Analyst: Analyses collected evidence.
4. Critic: Reviews research quality.
5. Synthesizer: Generates the final report.
 
## Features
 
- Multi-agent orchestration
- Web research integration
- LLM-powered analysis
- Research validation
- Structured API responses
- Secure API key configuration
 
## Setup
 
```bash
pip install -r requirements.txt
cp .env.example .env
AI Tools Directory - dealsbe.com
Find useful AI tools for content, code, design, research, and automation.
 
cat > tests/test_api.py <<'EOF'
from fastapi.testclient import TestClient
from app.main import app
import app.main as main_module
 
client = TestClient(app)
 
 
def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
 
 
def test_health():
    response = client.get("/health")
    assert response.status_code == 200
 
 
def test_research_success(monkeypatch):
    def fake_research(query):
        return {
            "query": query,
            "status": "completed",
            "final_report": "Test research report",
            "sources": []
        }
 
    monkeypatch.setattr(
        main_module, "run_research", fake_research
    )
 
    response = client.post(
        "/research",
        json={"query": "Research Agentic AI applications"}
    )
 
    assert response.status_code == 200
    assert response.json()["status"] == "completed"
 
 
def test_research_invalid_query():
    response = client.post(
        "/research",
        json={"query": "AI"}
    )
    assert response.status_code == 422
