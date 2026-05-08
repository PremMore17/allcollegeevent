from fastapi import APIRouter

router = APIRouter()

JOBS_DATA = [
    {
        "role": "Junior AI Engineer",
        "company": "OpenAI Partner",
        "salary": "₹12L - ₹18L",
        "experience": "Fresher / 0-1 Yr",
        "impact": "High Career Growth",
        "compatibility": 82
    },
    {
        "role": "Backend Developer",
        "company": "Fastify Corp",
        "salary": "₹8L - ₹12L",
        "experience": "Fresher",
        "impact": "Core infrastructure role",
        "compatibility": 75
    }
]

@router.get("/")
async def get_jobs():
    return JOBS_DATA