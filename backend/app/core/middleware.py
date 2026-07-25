import time
import uuid
import logging
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request, Response
from fastapi.responses import JSONResponse

logger = logging.getLogger(__name__)

class EnterpriseMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next) -> Response:
        request_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
        start_time = time.time()
        
        # Add request_id to state
        request.state.request_id = request_id
        
        try:
            response = await call_next(request)
            process_time = (time.time() - start_time) * 1000
            
            # Security and metric headers
            response.headers["X-Request-ID"] = request_id
            response.headers["X-Response-Time-MS"] = f"{process_time:.2f}"
            response.headers["X-Content-Type-Options"] = "nosniff"
            response.headers["X-Frame-Options"] = "DENY"
            response.headers["X-XSS-Protection"] = "1; mode=block"
            
            logger.info(
                f"Method={request.method} Path={request.url.path} Status={response.status_code} "
                f"Latency={process_time:.2f}ms RequestId={request_id}"
            )
            return response
        except Exception as exc:
            process_time = (time.time() - start_time) * 1000
            logger.error(f"Unhandled Exception for RequestId={request_id}: {exc}", exc_info=True)
            return JSONResponse(
                status_code=500,
                content={
                    "detail": "Internal Server Error",
                    "error_code": "INTERNAL_SERVER_ERROR",
                    "request_id": request_id,
                    "message": str(exc)
                },
                headers={
                    "X-Request-ID": request_id,
                    "X-Response-Time-MS": f"{process_time:.2f}"
                }
            )
