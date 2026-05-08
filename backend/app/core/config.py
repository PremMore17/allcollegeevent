import os
from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()

class Settings(BaseSettings):
    # This reads GEMINI_API_KEY from your .env file
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    
    # You can add other settings here (like MONGODB_URI)
    PROJECT_NAME: str = "AllCollegeEvent 2.0"

# This is the line your error is looking for!
settings = Settings()