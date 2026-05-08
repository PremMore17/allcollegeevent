from fastapi import APIRouter
from typing import List

router = APIRouter()

# Mock Dataset - In production, this would fetch from MongoDB
INTERNSHIPS_DB = [
    {
        "id": "1",
        "title": "AI Research Intern",
        "company": "NeuralLink Systems",
        "match_score": 94,
        "skills": ["Python", "PyTorch", "LLMs"],
        "duration": "6 Months",
        "type": "Remote",
        "ai_reason": "High match with your Deepverse project experience."
    },
    {
        "id": "2",
        "title": "Full Stack Developer",
        "company": "Vercel Partner",
        "match_score": 88,
        "skills": ["Next.js", "TypeScript", "Tailwind"],
        "duration": "3 Months",
        "type": "Onsite",
        "ai_reason": "Matches your current React/Node.js tech stack."
    }
]

@router.get("/")
async def get_internships():
    return INTERNSHIPS_DB