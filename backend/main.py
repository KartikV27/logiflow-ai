from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import db

app = FastAPI(title="Logistics AI Chat", version="0.1.0")
# Force reload: Fixed config override issue


# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],  # Angular dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_db_client():
    db.connect()

@app.on_event("shutdown")
async def shutdown_db_client():
    db.disconnect()

# Include API Router
from app.api.v1.api import api_router
from app.core.config import settings

app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/")
def read_root():
    return {"message": "Welcome to Logistics AI Chat API"}


