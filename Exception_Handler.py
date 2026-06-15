class AsyncAPIError(Exception):
    """Base class for all asyncAPI exceptions"""
    pass

class MaximumRetryAttemptsReached(AsyncAPIError):
    """Raised when all the retry attempts are exhausted"""
    pass

class InvalidUrl(AsyncAPIError):
    """Raised when an invalid URL is provided"""
    pass

class TimeoutError(AsyncAPIError):
    """Raised when a request runs out of time"""
    pass

class ResponseError(AsyncAPIError):
    """Raised when the server returns an error response instead of the expected data"""
    pass
 