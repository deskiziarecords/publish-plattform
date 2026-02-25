"""Health check endpoints."""
from fastapi import APIRouter
from typing import Dict, Any
from ...core.engine import PublishEngine
from ...core.logger import get_logger

router = APIRouter()
logger = get_logger(__name__)
engine = PublishEngine()

@router.get("/")
async def health_check() -> Dict[str, Any]:
    """Basic health check."""
    return {
        "status": "healthy",
        "service": "omni-publish-api"
    }
    
@router.get("/detailed")
async def detailed_health() -> Dict[str, Any]:
    """Detailed health check including adapters."""
    adapter_health = {}
    
    for name, adapter in engine.adapters.items():
        adapter_health[name] = await adapter.health_check()
        
    return {
        "status": "healthy",
        "adapters": adapter_health,
        "queue_size": engine.queue.queue.qsize()
    }
