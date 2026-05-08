from fastapi import APIRouter

router = APIRouter()

TESTS_DATA = [
    { 
        "title": "Quantitative Aptitude", 
        "duration": "30m", 
        "questions": 20, 
        "difficulty": "Hard" 
    },
    { 
        "title": "DSA: Graphs & Trees", 
        "duration": "45m", 
        "questions": 5, 
        "difficulty": "Expert" 
    },
    { 
        "title": "Logical Reasoning", 
        "duration": "20m", 
        "questions": 15, 
        "difficulty": "Medium" 
    },
]

@router.get("/")
async def get_tests():
    return TESTS_DATA