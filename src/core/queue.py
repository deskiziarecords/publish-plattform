"""Task queue manager for handling async publishing jobs."""
import json
from typing import Dict, Any, Optional
from datetime import datetime
import asyncio
from .logger import get_logger

logger = get_logger(__name__)

class TaskQueue:
    """Manages task queuing for publishing jobs."""
    
    def __init__(self, redis_url: Optional[str] = None):
        self.redis_url = redis_url
        self.queue = asyncio.Queue()
        self.active_tasks = set()
        
    async def enqueue(self, task: Dict[str, Any]) -> str:
        """Add a task to the queue."""
        task_id = f"task_{datetime.now().timestamp()}"
        task["id"] = task_id
        task["status"] = "pending"
        task["created_at"] = datetime.now().isoformat()
        
        await self.queue.put(task)
        logger.info(f"Task {task_id} enqueued")
        return task_id
        
    async def dequeue(self) -> Optional[Dict]:
        """Get next task from queue."""
        try:
            task = await asyncio.wait_for(self.queue.get(), timeout=1.0)
            task["status"] = "processing"
            task["started_at"] = datetime.now().isoformat()
            return task
        except asyncio.TimeoutError:
            return None
            
    async def process_queue(self, worker_count: int = 5):
        """Process tasks with multiple workers."""
        workers = []
        for i in range(worker_count):
            worker = asyncio.create_task(self._worker_loop(f"worker-{i}"))
            workers.append(worker)
            self.active_tasks.add(worker)
            
        await asyncio.gather(*workers)
        
    async def _worker_loop(self, worker_name: str):
        """Worker loop for processing tasks."""
        while True:
            task = await self.dequeue()
            if task:
                logger.info(f"{worker_name} processing task {task['id']}")
                await self._execute_task(task)
            await asyncio.sleep(0.1)
            
    async def _execute_task(self, task: Dict):
        """Execute a single task."""
        try:
            # Task execution logic here
            task["status"] = "completed"
            task["completed_at"] = datetime.now().isoformat()
            logger.info(f"Task {task['id']} completed")
        except Exception as e:
            task["status"] = "failed"
            task["error"] = str(e)
            task["failed_at"] = datetime.now().isoformat()
            logger.error(f"Task {task['id']} failed: {str(e)}")
