import json
import os
from datetime import datetime

DATA_PATH = "data/career_twins.json"
EVENTS_PATH = "data/events.json"

def seed_system():
    # Ensure directory exists
    os.makedirs("data", exist_ok=True)

    # 1. Seed Premium Events
    events = [
        {
            "id": "ev-001",
            "title": "Google Cloud AI Hackathon",
            "category": "Hackathon",
            "mode": "Online",
            "date": "May 24, 2026",
            "price": 0,
            "match": 98,
            "skills": ["Python", "TensorFlow", "Cloud Computing"],
            "organizer": "Google DSC"
        },
        {
            "id": "ev-002",
            "title": "FinTech Backend Internship",
            "category": "Internship",
            "mode": "Remote",
            "date": "June 01, 2026",
            "price": 0,
            "match": 85,
            "skills": ["FastAPI", "PostgreSQL", "Redis"],
            "organizer": "EClearnix"
        },
        {
            "id": "ev-003",
            "title": "Advanced React Performance Workshop",
            "category": "Workshop",
            "mode": "Offline",
            "date": "June 15, 2026",
            "price": 15,
            "match": 92,
            "skills": ["Next.js", "TypeScript", "Tailwind"],
            "organizer": "IEEE Student Branch"
        }
    ]

    with open(EVENTS_PATH, "w") as f:
        json.dump(events, f, indent=4)
    
    print("✅ System Seeded with Premium Opportunities.")

if __name__ == "__main__":
    seed_system()