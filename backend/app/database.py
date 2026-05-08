import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv()

class MongoDB:
    client: AsyncIOMotorClient = None
    db = None

db_manager = MongoDB()

async def connect_to_mongo():
    db_manager.client = AsyncIOMotorClient(os.getenv("MONGODB_URL"))
    db_manager.db = db_manager.client.get_database("career_os")
    print("Connected to MongoDB Atlas")

async def close_mongo_connection():
    db_manager.client.close()
    print("Closed MongoDB Connection")