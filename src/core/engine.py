"""Main orchestration engine for cross-platform publishing."""
import asyncio
from typing import Dict, List, Any
from .queue import TaskQueue
from .logger import get_logger
from .exceptions import PublishError

logger = get_logger(__name__)

class PublishEngine:
    """Orchestrates publishing across multiple platforms."""
    
    def __init__(self):
        self.queue = TaskQueue()
        self.adapters = {}
        
    def register_adapter(self, name: str, adapter: Any):
        """Register a platform adapter."""
        self.adapters[name] = adapter
        logger.info(f"Registered adapter: {name}")
        
    async def publish(self, content: Dict[str, Any], platforms: List[str]):
        """Publish content to specified platforms."""
        tasks = []
        for platform in platforms:
            if platform not in self.adapters:
                logger.error(f"Platform {platform} not registered")
                continue
                
            task = asyncio.create_task(
                self._publish_to_platform(platform, content)
            )
            tasks.append(task)
            
        results = await asyncio.gather(*tasks, return_exceptions=True)
        return self._process_results(results)
        
    async def _publish_to_platform(self, platform: str, content: Dict):
        """Publish to a single platform."""
        try:
            adapter = self.adapters[platform]
            result = await adapter.publish(content)
            logger.info(f"Successfully published to {platform}")
            return {platform: result}
        except Exception as e:
            logger.error(f"Failed to publish to {platform}: {str(e)}")
            raise PublishError(f"Platform {platform} error: {str(e)}")
            
    def _process_results(self, results: List) -> Dict:
        """Process and aggregate results."""
        successes = {}
        failures = {}
        
        for result in results:
            if isinstance(result, Exception):
                failures[str(result)] = failures.get(str(result), 0) + 1
            elif isinstance(result, dict):
                successes.update(result)
                
        return {
            "successes": successes,
            "failures": failures,
            "total_success": len(successes),
            "total_failure": len(failures)
        }
