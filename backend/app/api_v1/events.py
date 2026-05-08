from fastapi import APIRouter, HTTPException
from datetime import datetime

from app.services.gemini_service import ai_service
from app.db.json_db import read_json, write_json

# ROUTER INIT

router = APIRouter()

# =========================================================
# AI SEMANTIC EVENT SEARCH
# =========================================================

@router.get("/semantic-search")
async def ai_event_search(query: str):
    """
    Interprets natural language queries
    and ranks events by career relevance.
    """

    try:

        # MOCK EVENTS DATABASE

        mock_events = [

            {
                "id": "1",
                "title": "Devkraft 2026",
                "tags": ["AI", "Next.js", "Pune"]
            },

            {
                "id": "2",
                "title": "Smart India Hackathon",
                "tags": ["Hardware", "Software", "National"]
            }

        ]

        # AI RANKING

        ranked_results = await ai_service.get_team_recommendations(

            user_profile=f"Searching for: {query}",

            candidates=str(mock_events)

        )

        return {

            "query": query,

            "ranked_events": ranked_results

        }

    except Exception as e:

        raise HTTPException(

            status_code=500,

            detail=f"AI Search Error: {str(e)}"

        )

# =========================================================
# EVENT DETAIL PAGE
# =========================================================

@router.get("/{event_id}")
async def get_event_detail(event_id: str):
    """
    Fetches detailed event info.
    """

    return {

        "event_id": event_id,

        "title": "Devkraft 2026: AI Innovation",

        "match_score": 96,

        "skills": [

            "Next.js",

            "Gemini AI",

            "FastAPI",

            "System Design"

        ],

        "xp_reward": 250

    }

# =========================================================
# EVENT REGISTRATION SYSTEM
# =========================================================

@router.post("/register")
async def register_event(registration: dict):

    """
    Saves event registrations
    into career_twins.json
    """

    try:

        # READ EXISTING DATA

        data = read_json("career_twins.json")

        # APPEND NEW EVENT

        data.append({

            "event_id": registration.get("eventId"),

            "event_title": registration.get(
                "title",
                "Unknown Event"
            ),

            "timestamp": datetime.now().isoformat(),

            "status": "Confirmed",

            "xp_reward": 250

        })

        # SAVE BACK

        write_json(
            "career_twins.json",
            data
        )

        return {

            "status": "success",

            "message": "XP Synced to Cloud"

        }

    except Exception as e:

        raise HTTPException(

            status_code=500,

            detail=f"Registration Error: {str(e)}"

        )