from app.api.v1.auth import router as auth_router
from app.api.v1.learning import router as learning_router
from app.api.v1.ai import router as ai_router

__all__ = [
    "auth_router",
    "learning_router", 
    "ai_router"
] 