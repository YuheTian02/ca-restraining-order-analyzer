"""
FastAPI application entry point
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router
from app.core.config import settings

app = FastAPI(
    title="CA Legal Case Analyzer API",
    description="Rule-based analysis system for California civil harassment restraining orders based on CCP §527.6",
    version="1.0.0"
)

# CORS configuration (allow frontend to call API)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(router, prefix="/v1", tags=["analysis"])


@app.get("/")
async def root():
    return {
        "message": "CA Legal Case Analyzer API",
        "docs": "/docs",
        "health": "/v1/health"
    }

