from pydantic import BaseModel, Field
from typing import List, Optional

class CareerTwin(BaseModel):
    match_score: int
    top_skills: List[str]
    skill_gaps: List[str]
    ai_reasoning: str
    target_role: str

class UserProfile(BaseModel):
    username: str
    department: str = "Computer Engineering"
    career_twin: Optional[CareerTwin] = None