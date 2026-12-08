from pydantic import BaseModel, Field
from typing import List, Optional
 
 
class ResearchRequest(BaseModel):
    query: str = Field(min_length=10, max_length=2000)
 
 
class Source(BaseModel):
    title: str
    url: str
    snippet: str
 
 
class ResearchReport(BaseModel):
    query: str
    executive_summary: str
    key_findings: List[str]
    sources: List[Source]
    limitations: List[str]
    conclusion: str
    status: str = "completed"
