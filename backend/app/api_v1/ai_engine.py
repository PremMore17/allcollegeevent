from fastapi import APIRouter, HTTPException, UploadFile, File, Form

from app.services.gemini_service import ai_service

from app.db.json_db import read_json, write_json

router = APIRouter()


@router.post("/generate-twin")
async def create_twin(
    file: UploadFile = File(...),
    goals: str = Form(...)
):

    try:

        # =====================================
        # READ FILE
        # =====================================

        contents = await file.read()

        resume_summary = (
            f"File: {file.filename} "
            f"({len(contents)} bytes)"
        )

        # =====================================
        # GENERATE AI CAREER TWIN
        # =====================================

        result = await ai_service.generate_career_twin(
            resume_summary,
            goals
        )

        # =====================================
        # FALLBACK MOCK DATA
        # =====================================

        if not result or "error" in result:

            result = {
                "readiness_score": 75,

                "skills_radar": {
                    "AI": 8,
                    "Backend": 7,
                    "Frontend": 6,
                    "DevOps": 5,
                    "Soft Skills": 9
                },

                "skill_gaps": [
                    "Cloud Architecture",
                    "Docker",
                    "Advanced Vector DBs"
                ],

                "growth_roadmap": [
                    "Complete Eclearnix AI Course",
                    "Build a RAG Pipeline"
                ],

                "ai_persona_insight":
                "A proactive engineer with a strong foundation in AI-driven tools."
            }

        # =====================================
        # SAVE TO JSON DATABASE
        # =====================================

        career_twins = read_json("career_twins.json")

        career_twins.append({

            "resume_file": file.filename,

            "goals": goals,

            "career_twin": result

        })

        write_json(
            "career_twins.json",
            career_twins
        )

        # =====================================
        # RETURN RESULT
        # =====================================

        return {
            "success": True,
            "data": result
        }

    except Exception as e:

        print(f"BACKEND ERROR: {str(e)}")

        return {

            "success": False,

            "data": {

                "readiness_score": 50,

                "skills_radar": {
                    "System": 5,
                    "Code": 5,
                    "Logic": 5,
                    "Speed": 5,
                    "AI": 5
                },

                "skill_gaps": [
                    "Error analyzing file"
                ],

                "growth_roadmap": [
                    "Check backend logs"
                ],

                "ai_persona_insight":
                "System is in debug mode."
            }
        }