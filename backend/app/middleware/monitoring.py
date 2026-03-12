"""
Monitoring Middleware for Yoruba Cultural Platform
Provides comprehensive logging, metrics, and performance monitoring
"""
import time
import psutil
import asyncio
from typing import Callable, Dict, Any
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
import structlog
from datetime import datetime

logger = structlog.get_logger()

class MonitoringMiddleware(BaseHTTPMiddleware):
    """Advanced monitoring middleware for production tracking"""
    
    def __init__(self, app, enable_metrics: bool = True):
        super().__init__(app)
        self.enable_metrics = enable_metrics
        self.request_count = 0
        self.error_count = 0
        self.start_time = time.time()
        
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        start_time = time.time()
        
        # Get system metrics
        system_metrics = self._get_system_metrics() if self.enable_metrics else None
        
        try:
            response = await call_next(request)
            
            # Calculate response time
            process_time = time.time() - start_time
            
            # Log successful request
            log_data = {
                "event": "request_completed",
                "method": request.method,
                "url": str(request.url),
                "status_code": response.status_code,
                "process_time": process_time,
                "user_agent": request.headers.get("user-agent"),
                "ip": self._get_client_ip(request),
                "timestamp": datetime.utcnow().isoformat(),
                "request_id": self._get_request_id(request)
            }
            
            if system_metrics:
                log_data.update(system_metrics)
            
            logger.info("request_completed", **log_data)
            
            # Update metrics
            if self.enable_metrics:
                self.request_count += 1
                
            # Add performance headers
            response.headers["X-Response-Time"] = f"{process_time:.3f}s"
            response.headers["X-Request-ID"] = self._get_request_id(request)
            
            return response
            
        except Exception as error:
            # Calculate error response time
            process_time = time.time() - start_time
            
            # Log error
            log_data = {
                "event": "request_error",
                "method": request.method,
                "url": str(request.url),
                "error": str(error),
                "error_type": type(error).__name__,
                "process_time": process_time,
                "user_agent": request.headers.get("user-agent"),
                "ip": self._get_client_ip(request),
                "timestamp": datetime.utcnow().isoformat(),
                "request_id": self._get_request_id(request)
            }
            
            if system_metrics:
                log_data.update(system_metrics)
            
            logger.error("request_error", **log_data)
            
            # Update error metrics
            if self.enable_metrics:
                self.error_count += 1
            
            # Re-raise the exception
            raise
    
    def _get_client_ip(self, request: Request) -> str:
        """Get client IP address from request"""
        forwarded_for = request.headers.get("x-forwarded-for")
        if forwarded_for:
            return forwarded_for.split(",")[0].strip()
        return request.client.host if request.client else "unknown"
    
    def _get_request_id(self, request: Request) -> str:
        """Generate or get request ID for tracing"""
        return request.headers.get("x-request-id", f"req_{int(time.time() * 1000)}")
    
    def _get_system_metrics(self) -> Dict[str, Any]:
        """Get system performance metrics"""
        try:
            # CPU usage
            cpu_percent = psutil.cpu_percent(interval=None)
            
            # Memory usage
            memory = psutil.virtual_memory()
            memory_percent = memory.percent
            
            # Disk usage
            disk = psutil.disk_usage('/')
            disk_percent = disk.percent
            
            # Process info
            process = psutil.Process()
            process_memory = process.memory_info()
            
            # Uptime
            uptime = time.time() - self.start_time
            
            return {
                "system_cpu_percent": cpu_percent,
                "system_memory_percent": memory_percent,
                "system_disk_percent": disk_percent,
                "process_memory_mb": process_memory.rss / 1024 / 1024,
                "process_cpu_percent": process.cpu_percent(),
                "uptime_seconds": uptime,
                "total_requests": self.request_count,
                "error_rate": self.error_count / max(self.request_count, 1)
            }
        except Exception as e:
            logger.warning("failed_to_get_system_metrics", error=str(e))
            return {}

class HealthCheckMiddleware(BaseHTTPMiddleware):
    """Health check middleware for monitoring services"""
    
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        if request.url.path == "/health/detailed":
            return await self._detailed_health_check()
        
        return await call_next(request)
    
    async def _detailed_health_check(self) -> Response:
        """Return detailed health check information"""
        try:
            # System metrics
            cpu_percent = psutil.cpu_percent(interval=None)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            # Process metrics
            process = psutil.Process()
            process_memory = process.memory_info()
            
            health_data = {
                "status": "healthy",
                "timestamp": datetime.utcnow().isoformat(),
                "version": "1.0.0",
                "environment": os.getenv("ENVIRONMENT", "development"),
                "system": {
                    "cpu_percent": cpu_percent,
                    "memory_percent": memory.percent,
                    "disk_percent": disk.percent,
                    "memory_total_gb": memory.total / (1024**3),
                    "memory_available_gb": memory.available / (1024**3),
                    "disk_total_gb": disk.total / (1024**3),
                    "disk_free_gb": disk.free / (1024**3)
                },
                "process": {
                    "pid": process.pid,
                    "memory_mb": process_memory.rss / (1024**2),
                    "cpu_percent": process.cpu_percent(),
                    "threads": process.num_threads(),
                    "create_time": datetime.fromtimestamp(process.create_time()).isoformat()
                },
                "services": {
                    "database": await self._check_database_health(),
                    "redis": await self._check_redis_health(),
                    "ai_service": await self._check_ai_service_health()
                }
            }
            
            return JSONResponse(
                status_code=200,
                content=health_data
            )
            
        except Exception as e:
            logger.error("health_check_failed", error=str(e))
            return JSONResponse(
                status_code=503,
                content={
                    "status": "unhealthy",
                    "error": str(e),
                    "timestamp": datetime.utcnow().isoformat()
                }
            )
    
    async def _check_database_health(self) -> Dict[str, Any]:
        """Check database connectivity"""
        try:
            from app.database import get_db
            
            # Test database connection
            db = next(get_db())
            db.execute("SELECT 1")
            db.close()
            
            return {
                "status": "healthy",
                "connection": "ok"
            }
        except Exception as e:
            return {
                "status": "unhealthy",
                "error": str(e)
            }
    
    async def _check_redis_health(self) -> Dict[str, Any]:
        """Check Redis connectivity"""
        try:
            import redis
            
            redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
            r = redis.from_url(redis_url)
            r.ping()
            
            return {
                "status": "healthy",
                "connection": "ok"
            }
        except Exception as e:
            return {
                "status": "unhealthy",
                "error": str(e)
            }
    
    async def _check_ai_service_health(self) -> Dict[str, Any]:
        """Check AI service availability"""
        try:
            openai_key = os.getenv("OPENAI_API_KEY")
            if openai_key:
                return {
                    "status": "healthy",
                    "service": "openai",
                    "configured": True
                }
            else:
                return {
                    "status": "disabled",
                    "service": "openai",
                    "configured": False
                }
        except Exception as e:
            return {
                "status": "unhealthy",
                "error": str(e)
            }

class MetricsCollector:
    """Collects and aggregates application metrics"""
    
    def __init__(self):
        self.metrics = {
            "requests_total": 0,
            "requests_success": 0,
            "requests_error": 0,
            "response_time_sum": 0.0,
            "response_time_count": 0,
            "active_users": set(),
            "odu_sessions": 0,
            "ai_generations": 0
        }
    
    def record_request(self, method: str, status_code: int, response_time: float):
        """Record request metrics"""
        self.metrics["requests_total"] += 1
        
        if 200 <= status_code < 400:
            self.metrics["requests_success"] += 1
        else:
            self.metrics["requests_error"] += 1
        
        self.metrics["response_time_sum"] += response_time
        self.metrics["response_time_count"] += 1
    
    def record_user_activity(self, user_id: str):
        """Record user activity"""
        self.metrics["active_users"].add(user_id)
    
    def record_odu_session(self):
        """Record Odù guidance session"""
        self.metrics["odu_sessions"] += 1
    
    def record_ai_generation(self):
        """Record AI content generation"""
        self.metrics["ai_generations"] += 1
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get current metrics"""
        avg_response_time = (
            self.metrics["response_time_sum"] / max(self.metrics["response_time_count"], 1)
        )
        
        return {
            "requests_total": self.metrics["requests_total"],
            "requests_success": self.metrics["requests_success"],
            "requests_error": self.metrics["requests_error"],
            "success_rate": (
                self.metrics["requests_success"] / max(self.metrics["requests_total"], 1)
            ),
            "average_response_time": avg_response_time,
            "active_users_count": len(self.metrics["active_users"]),
            "odu_sessions": self.metrics["odu_sessions"],
            "ai_generations": self.metrics["ai_generations"]
        }
    
    def reset_metrics(self):
        """Reset all metrics"""
        self.metrics = {
            "requests_total": 0,
            "requests_success": 0,
            "requests_error": 0,
            "response_time_sum": 0.0,
            "response_time_count": 0,
            "active_users": set(),
            "odu_sessions": 0,
            "ai_generations": 0
        }

# Global metrics collector
metrics_collector = MetricsCollector()
