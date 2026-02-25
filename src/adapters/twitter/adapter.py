"""Twitter/X API v2 adapter implementation."""
from typing import Dict, Any, List
import tweepy
from ..base import BaseAdapter
from ...core.logger import get_logger
from ...core.exceptions import PlatformAuthenticationError

logger = get_logger(__name__)

class TwitterAdapter(BaseAdapter):
    """Adapter for Twitter/X platform."""
    
    def get_required_config(self) -> list:
        return [
            "api_key",
            "api_secret",
            "access_token",
            "access_token_secret"
        ]
        
    async def authenticate(self) -> bool:
        """Authenticate with Twitter API."""
        try:
            auth = tweepy.OAuthHandler(
                self.config["api_key"],
                self.config["api_secret"]
            )
            auth.set_access_token(
                self.config["access_token"],
                self.config["access_token_secret"]
            )
            self.api = tweepy.API(auth)
            self.client = tweepy.Client(
                consumer_key=self.config["api_key"],
                consumer_secret=self.config["api_secret"],
                access_token=self.config["access_token"],
                access_token_secret=self.config["access_token_secret"]
            )
            
            # Verify credentials
            self.api.verify_credentials()
            logger.info("Twitter authentication successful")
            return True
            
        except Exception as e:
            logger.error(f"Twitter authentication failed: {str(e)}")
            raise PlatformAuthenticationError(f"Twitter auth failed: {str(e)}")
            
    async def validate_content(self, content: Dict[str, Any]) -> bool:
        """Validate tweet content."""
        text = content.get("text", "")
        
        if not text:
            raise ValueError("Tweet text cannot be empty")
            
        if len(text) > 280:
            raise ValueError(f"Tweet too long: {len(text)} > 280 characters")
            
        return True
        
    async def publish(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """Publish a tweet."""
        try:
            await self.validate_content(content)
            
            # Handle media if present
            media_ids = []
            if "media" in content:
                for media_path in content["media"]:
                    media = self.api.media_upload(media_path)
                    media_ids.append(media.media_id)
                    
            # Post tweet
            response = self.client.create_tweet(
                text=content["text"],
                media_ids=media_ids if media_ids else None
            )
            
            logger.info(f"Tweet published successfully: {response.data['id']}")
            return {
                "platform": "twitter",
                "tweet_id": response.data["id"],
                "url": f"https://twitter.com/user/status/{response.data['id']}"
            }
            
        except Exception as e:
            logger.error(f"Failed to publish tweet: {str(e)}")
            raise
