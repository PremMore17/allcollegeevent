from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# =========================================
# DATABASE CONNECTION
# =========================================
from app.database import (
    connect_to_mongo,
    close_mongo_connection
)

# =========================================
# IMPORT ROUTERS
# =========================================
from app.api_v1 import (
    users,
    events,
    ai_engine,
    internships,
    jobs,
    hackathons,
    tests
)

# =========================================
# INITIALIZE FASTAPI
# =========================================
app = FastAPI(
    title="AllCollegeEvent AI Backend",
    version="1.0.0"
)

# =========================================
# DATABASE STARTUP
# =========================================
@app.on_event("startup")
async def startup_db_client():

    await connect_to_mongo()

    print("✅ MongoDB Connected Successfully")


# =========================================
# DATABASE SHUTDOWN
# =========================================
@app.on_event("shutdown")
async def shutdown_db_client():

    await close_mongo_connection()

    print("❌ MongoDB Connection Closed")


# =========================================
# CORS MIDDLEWARE
# =========================================
app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://localhost:3000"
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)

# =========================================
# INCLUDE ROUTERS
# =========================================

app.include_router(
    users.router,
    prefix="/api/v1/users",
    tags=["Users"]
)

app.include_router(
    events.router,
    prefix="/api/v1/events",
    tags=["Events"]
)

app.include_router(
    ai_engine.router,
    prefix="/api/v1/ai",
    tags=["AI"]
)

app.include_router(
    internships.router,
    prefix="/api/v1/internships",
    tags=["Internships"]
)

app.include_router(
    jobs.router,
    prefix="/api/v1/jobs",
    tags=["Jobs"]
)

app.include_router(
    hackathons.router,
    prefix="/api/v1/hackathons",
    tags=["Hackathons"]
)

app.include_router(
    tests.router,
    prefix="/api/v1/tests",
    tags=["Tests"]
)

# =========================================
# ROOT ROUTE
# =========================================
@app.get("/")
def home():

    return {
        "success": True,
        "message": "🚀 AllCollegeEvent AI Backend Running",
        "version": "1.0.0",
        "status": "healthy"
    }