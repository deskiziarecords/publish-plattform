"""Publish API routes."""
from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from ...core.engine import PublishEngine
from ...core.logger import get_logger

router = APIRouter()
logger = get_logger(__name__)
engine = PublishEngine()

class PublishRequest(BaseModel):
    """Publish request model."""
    content: Dict[str, Any]
    platforms: List[str]
    schedule: Optional[str] = None
    
class PublishResponse(BaseModel):
    """Publish response model."""
    job_id: str
    status: str
    message: str
    
@router.post("/", response_model=PublishResponse)
async def publish_content(
    request: PublishRequest,
    background_tasks: BackgroundTasks
):
    """Publish content to multiple platforms."""
    try:
        # Validate platforms
        for platform in request.platforms:
            if platform not in engine.adapters:
                raise HTTPException(
                    status_code=400,
                    detail=f"Platform {platform} not supported"
                )
                
        # Create publish job
        if request.schedule:
            # Schedule for later
            job_id = await engine.queue.schedule(
                request.dict(),
                request.schedule
            )
            status = "scheduled"
            message = f"Content scheduled for {request.schedule}"
        else:
            # Publish immediately
            background_tasks.add_task(
                engine.publish,
                request.content,
                request.platforms
            )
            job_id = f"job_{id(request)}"
            status = "processing"
            message = "Content publishing started"
            
        logger.info(f"Publish request received: {job_id}")
        return PublishResponse(
            job_id=job_id,
            status=status,
            message=message
        )
        
    except Exception as e:
        logger.error(f"Publish request failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
        
@router.get("/status/{job_id}")
async def get_publish_status(job_id: str):
    """Get status of a publish job."""
    # Implementation for getting job status
    return {"job_id": job_id, "status": "completed"}
