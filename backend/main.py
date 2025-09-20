from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.database import engine, Base
from app.api.v1 import auth_router, learning_router, ai_router
from app.models import *  # Import all models to register them

# Create FastAPI app
app = FastAPI(
    title="AI Quiz Platform - MVP",
    description="AI-powered learning platform with SuperMemo algorithm",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_router, prefix="/api/v1")
app.include_router(learning_router, prefix="/api/v1")
app.include_router(ai_router, prefix="/api/v1")


@app.get("/")
def read_root():
    return {"message": "AI Quiz Platform MVP Backend"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    # Create database tables only when running the application
    Base.metadata.create_all(bind=engine)
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 