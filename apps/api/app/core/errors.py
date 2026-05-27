from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


class AppError(Exception):
    code = "app_error"
    status = 400

    def __init__(self, message: str, code: str | None = None, status: int | None = None):
        self.message = message
        if code:
            self.code = code
        if status:
            self.status = status


class NotFound(AppError):
    code, status = "not_found", 404


class Forbidden(AppError):
    code, status = "forbidden", 403


class BadRequest(AppError):
    code, status = "bad_request", 400


def register_exception_handlers(app: FastAPI):
    @app.exception_handler(AppError)
    async def _handler(_: Request, exc: AppError):
        return JSONResponse(
            status_code=exc.status,
            content={"error": {"code": exc.code, "message": exc.message}},
        ) 
