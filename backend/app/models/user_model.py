from pydantic import BaseModel, Field
from typing import List, Dict, Optional

class CareerTwinSchema(BaseModel):
    readiness_score: int
    skills_radar: Dict[str, int]
    skill_gaps: List[str]
    growth_roadmap: List[str]
    ai_persona_insight: str

class UserProfile(BaseModel):
    name: str
    email: str
    institution: str = "Dr. D. Y. Patil Institute of Technology"
    xp: int = 0
    rank: Optional[int] = None
    career_twin: Optional[CareerTwinSchema] = None
    projects: List[Dict[str, str]] = []
    
    class Config:
        schema_extra = {
            "example": {
                "name": "Prem More",
                "email": "prem@example.com",
                "xp": 2450,
                "career_twin": {
                    "readiness_score": 82,
                    "skills_radar": {"Frontend": 8, "Backend": 6, "AI": 9},
                    "skill_gaps": ["Kubernetes", "Redis"],
                    "growth_roadmap": ["Step 1", "Step 2"],
                    "ai_persona_insight": "A visionary AI Architect."
                }
            }
        }