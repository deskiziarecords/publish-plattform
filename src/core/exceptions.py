"""Custom exception classes for the publishing system."""

class PublishError(Exception):
    """Base exception for publishing errors."""
    pass

class PlatformAuthenticationError(PublishError):
    """Raised when platform authentication fails."""
    pass

class ContentValidationError(PublishError):
    """Raised when content fails validation."""
    pass

class RateLimitError(PublishError):
    """Raised when platform rate limits are hit."""
    pass

class AdapterNotFoundError(PublishError):
    """Raised when a requested platform adapter is not found."""
    pass

class TransformationError(PublishError):
    """Raised when content transformation fails."""
    pass

class QueueError(Exception):
    """Base exception for queue operations."""
    pass

class QueueFullError(QueueError):
    """Raised when the queue is full."""
    pass

class TaskTimeoutError(QueueError):
    """Raised when a task times out."""
    pass
