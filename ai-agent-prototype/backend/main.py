from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import logging
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Import routers
from routers import modules, chat, sop, search, health

# Lifespan context
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("🚀 Starting AI Agent Backend")
    yield
    # Shutdown
    logger.info("🛑 Shutting down AI Agent Backend")

# Create FastAPI app
app = FastAPI(
    title="PT Mayora AI Agent API",
    description="AI Assistant untuk PT Mayora Indah Tbk",
    version="1.0.0",
    lifespan=lifespan
)

# CORS Configuration
origins = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, prefix="", tags=["health"])
app.include_router(modules.router, prefix="/api/v1/modules", tags=["modules"])
app.include_router(chat.router, prefix="/api/v1/chat", tags=["chat"])
app.include_router(sop.router, prefix="/api/v1/sop", tags=["sop"])
app.include_router(search.router, prefix="/api/v1/search", tags=["search"])

# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    logger.error(f"Unexpected error: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error", "error": str(exc)}
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
