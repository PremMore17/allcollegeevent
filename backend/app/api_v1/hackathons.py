from fastapi import APIRouter

router = APIRouter()

# Mock dataset for hackathon events
HACKATHONS_DATA = [
    {
        "title": "Smart India Hackathon 2026",
        "org": "Government of India",
        "match": 98,
        "impact": "Fills System Design & Cloud Gaps",
        "prize": "₹1,00,000",
        "tags": ["AI", "Blockchain", "Social Impact"]
    },
    {
        "title": "Google Solution Challenge",
        "org": "Google Developers",
        "match": 85,
        "impact": "Improves Flutter & Firebase scores",
        "prize": "$10,000",
        "tags": ["Mobile", "Sustainability"]
    }
]

@router.get("/")
async def get_hackathons():
    """
    Returns a list of hackathons curated for the user's Career Twin.
    """
    return HACKATHONS_DATA