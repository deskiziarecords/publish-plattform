"""FastAPI application entry point."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import publish, health
from .middleware.auth import AuthMiddleware
from ..core.logger import get_logger

logger = get_logger(__name__)

app = FastAPI(
    title="Omni-Publish Automation API",
    description="Cross-platform content publishing API",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add authentication middleware
app.add_middleware(AuthMiddleware)

# Include routers
app.include_router(publish.router, prefix="/api/v1/publish", tags=["publish"])
app.include_router(health.router, prefix="/api/v1/health", tags=["health"])

@app.on_event("startup")
async def startup_event():
    """Initialize application on startup."""
    logger.info("Starting Omni-Publish Automation API")
    
@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown."""
    logger.info("Shutting down Omni-Publish Automation API")
    
@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Omni-Publish Automation API",
        "version": "1.0.0",
        "docs": "/docs"
    }
