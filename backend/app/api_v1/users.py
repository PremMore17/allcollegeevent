from fastapi import APIRouter
from app.db.json_db import read_json

router = APIRouter()

@router.get("/me")
async def get_my_profile():
    """
    Fetches the most recent Career Twin analysis from the JSON database.
    """
    try:
        # Load the career twins list from your new JSON storage
        career_twins = read_json("career_twins.json")
        
        if not career_twins or len(career_twins) == 0:
            return {"message": "No profile found", "result": None}
        
        # Return the very last analysis saved (the most recent one)
        return career_twins[-1]
    except Exception as e:
        return {"error": str(e), "result": None}