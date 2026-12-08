# Multi-Agent Research System
 
An AI-powered multi-agent research assistant that plans research tasks, gathers web information, analyses findings, reviews evidence and generates structured reports.
 
## Architecture
 
User Query
→ Planner Agent
→ Research Agent
→ Source Validation
→ Analyst Agent
→ Critic Agent
→ Synthesis Agent
→ Final Research Report
 
## Tech Stack
 
- Python
- FastAPI
- Groq LLM API
- OpenAI Python SDK
- DuckDuckGo Search
- Streamlit
- Pydantic
- Pytest
 
## Agents
 
1. Planner Agent – Decomposes research questions.
2. Research Agent – Collects web search results.
3. Analyst Agent – Analyses gathered information.
4. Critic Agent – Reviews research quality.
5. Synthesizer Agent – Generates the final report.
 
## Features
 
- Multi-agent orchestration
- LLM-powered research planning
- Web search integration
- Source validation and deduplication
- Research analysis and review
- FastAPI backend
- Streamlit dashboard
- Markdown report download
- Automated tests
- GitHub Actions CI
 
## Setup
 
Install dependencies:
 
pip install -r requirements.txt
 
Copy .env.example to .env and configure:
 
GROQ_API_KEY=your_api_key
MODEL_NAME=openai/gpt-oss-20b
 
Never commit your actual API key.
 
## Run Backend
 
uvicorn app.main:app --host 0.0.0.0 --port 8000
 
## Run Dashboard
 
streamlit run dashboard.py
 
Configure API_BASE_URL when using a separately hosted backend.
 
## Run Tests
 
pytest -v
 
## Current Limitations
 
- Sequential agent execution.
- Search snippets rather than full webpage extraction.
- Basic source validation, not factual verification.
- Live end-to-end execution and deployment require separate verification.
 
## Future Improvements
 
- LangGraph orchestration
- Parallel agent execution
- Structured report validation
- Citation-level evidence tracking
- Agent evaluation metrics
- Production deployment and monitoring
 
## Author
 
Jeevanshi Gautam
