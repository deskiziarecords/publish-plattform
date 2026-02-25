"""Abstract base class for all platform adapters."""
from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from ..core.logger import get_logger

logger = get_logger(__name__)

class BaseAdapter(ABC):
    """Abstract base class that all platform adapters must implement."""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.name = self.__class__.__name__
        self.validate_config()
        
    @abstractmethod
    async def authenticate(self) -> bool:
        """Authenticate with the platform."""
        pass
        
    @abstractmethod
    async def publish(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """Publish content to the platform."""
        pass
        
    @abstractmethod
    async def validate_content(self, content: Dict[str, Any]) -> bool:
        """Validate content before publishing."""
        pass
        
    def validate_config(self) -> bool:
        """Validate adapter configuration."""
        required_fields = self.get_required_config()
        missing_fields = [
            field for field in required_fields 
            if field not in self.config
        ]
        
        if missing_fields:
            raise ValueError(
                f"Missing required config fields: {missing_fields}"
            )
        return True
        
    @abstractmethod
    def get_required_config(self) -> list:
        """Return list of required configuration fields."""
        pass
        
    async def health_check(self) -> Dict[str, Any]:
        """Check adapter health status."""
        try:
            auth_status = await self.authenticate()
            return {
                "status": "healthy" if auth_status else "unhealthy",
                "authenticated": auth_status,
                "adapter": self.name
            }
        except Exception as e:
            logger.error(f"Health check failed for {self.name}: {str(e)}")
            return {
                "status": "unhealthy",
                "error": str(e),
                "adapter": self.name
            }
