"""
Error Handling Middleware for Yoruba Cultural Platform
Provides centralized error handling and logging
"""
import time
import traceback
from typing import Callable
from fastapi import Request, Response
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
import structlog

logger = structlog.get_logger()

class ErrorHandlingMiddleware(BaseHTTPMiddleware):
    """Centralized error handling middleware"""
    
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        start_time = time.time()
        
        try:
            response = await call_next(request)
            
            # Log successful requests
            process_time = time.time() - start_time
            logger.info(
                "request_completed",
                method=request.method,
                url=str(request.url),
                status_code=response.status_code,
                process_time=process_time,
                user_agent=request.headers.get("user-agent"),
                ip=self._get_client_ip(request)
            )
            
            return response
            
        except Exception as error:
            # Log the error
            process_time = time.time() - start_time
            logger.error(
                "request_error",
                method=request.method,
                url=str(request.url),
                error=str(error),
                error_type=type(error).__name__,
                traceback=traceback.format_exc(),
                process_time=process_time,
                user_agent=request.headers.get("user-agent"),
                ip=self._get_client_ip(request)
            )
            
            # Return appropriate error response
            return self._create_error_response(error, request)
    
    def _get_client_ip(self, request: Request) -> str:
        """Extract client IP from request"""
        # Check for forwarded headers
        forwarded_for = request.headers.get("x-forwarded-for")
        if forwarded_for:
            return forwarded_for.split(",")[0].strip()
        
        real_ip = request.headers.get("x-real-ip")
        if real_ip:
            return real_ip
        
        # Fallback to client host
        return request.client.host if request.client else "unknown"
    
    def _create_error_response(self, error: Exception, request: Request) -> JSONResponse:
        """Create appropriate error response based on error type"""
        
        # Import here to avoid circular imports
        from fastapi import HTTPException, status
        
        if isinstance(error, HTTPException):
            # FastAPI HTTP exceptions
            return JSONResponse(
                status_code=error.status_code,
                content={
                    "error": error.detail,
                    "status_code": error.status_code,
                    "path": str(request.url.path),
                    "timestamp": time.time()
                }
            )
        
        # Database errors
        if "connection" in str(error).lower() or "timeout" in str(error).lower():
            return JSONResponse(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                content={
                    "error": "Database service temporarily unavailable",
                    "status_code": 503,
                    "path": str(request.url.path),
                    "timestamp": time.time()
                }
            )
        
        # Authentication errors
        if "authentication" in str(error).lower() or "token" in str(error).lower():
            return JSONResponse(
                status_code=status.HTTP_401_UNAUTHORIZED,
                content={
                    "error": "Authentication failed",
                    "status_code": 401,
                    "path": str(request.url.path),
                    "timestamp": time.time()
                }
            )
        
        # Validation errors
        if "validation" in str(error).lower() or "invalid" in str(error).lower():
            return JSONResponse(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                content={
                    "error": "Invalid request data",
                    "status_code": 422,
                    "path": str(request.url.path),
                    "timestamp": time.time()
                }
            )
        
        # Generic server error
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "error": "Internal server error",
                "status_code": 500,
                "path": str(request.url.path),
                "timestamp": time.time()
            }
        )

class RateLimitMiddleware(BaseHTTPMiddleware):
    """Rate limiting middleware"""
    
    def __init__(self, app, calls: int = 100, period: int = 60):
        super().__init__(app)
        self.calls = calls
        self.period = period
        self.clients = {}
    
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        client_ip = self._get_client_ip(request)
        current_time = time.time()
        
        # Clean old entries
        self._cleanup_old_entries(current_time)
        
        # Check rate limit
        if client_ip in self.clients:
            requests = self.clients[client_ip]
            recent_requests = [
                req_time for req_time in requests 
                if current_time - req_time < self.period
            ]
            
            if len(recent_requests) >= self.calls:
                return JSONResponse(
                    status_code=429,
                    content={
                        "error": "Rate limit exceeded",
                        "limit": self.calls,
                        "period": self.period,
                        "retry_after": int(self.period - (current_time - recent_requests[0]))
                    }
                )
            
            # Add current request
            self.clients[client_ip].append(current_time)
        else:
            self.clients[client_ip] = [current_time]
        
        return await call_next(request)
    
    def _get_client_ip(self, request: Request) -> str:
        """Extract client IP from request"""
        forwarded_for = request.headers.get("x-forwarded-for")
        if forwarded_for:
            return forwarded_for.split(",")[0].strip()
        
        return request.client.host if request.client else "unknown"
    
    def _cleanup_old_entries(self, current_time: float):
        """Remove old entries from rate limiting tracking"""
        cutoff_time = current_time - self.period
        
        for client_ip in list(self.clients.keys()):
            self.clients[client_ip] = [
                req_time for req_time in self.clients[client_ip]
                if req_time > cutoff_time
            ]
            
            # Remove empty client entries
            if not self.clients[client_ip]:
                del self.clients[client_ip]

class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    """Security headers middleware"""
    
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        response = await call_next(request)
        
        # Add security headers
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; "
            "script-src 'self' 'unsafe-inline' 'unsafe-eval'; "
            "style-src 'self' 'unsafe-inline'; "
            "img-src 'self' data: https:; "
            "font-src 'self' https:; "
            "connect-src 'self' https:; "
            "frame-ancestors 'none';"
        )
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["Permissions-Policy"] = "geolocation=(), microphone=(), camera=()"
        
        return response
