"""Authentication middleware."""
from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Optional
import os
import hmac

class AuthMiddleware(BaseHTTPMiddleware):
    """API Key authentication middleware."""
    
    async def dispatch(self, request: Request, call_next):
        # Skip auth for docs and health checks
        if request.url.path in ["/docs", "/openapi.json", "/"]:
            return await call_next(request)
            
        # Check for API key
        api_key = request.headers.get("X-API-Key")
        expected_key = os.getenv("API_KEY", "default-dev-key")
        
        if not api_key or not self.verify_api_key(api_key, expected_key):
            raise HTTPException(status_code=401, detail="Invalid API key")
            
        return await call_next(request)
        
    def verify_api_key(self, provided: str, expected: str) -> bool:
        """Constant-time comparison of API keys."""
        return hmac.compare_digest(provided.encode(), expected.encode())
