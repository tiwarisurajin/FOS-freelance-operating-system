from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse


class AppError(Exception):
    """Base error for domain and application failures."""

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


STATUS_MAP: dict[type[AppError], int] = {}


def register_exception_handlers(app: FastAPI) -> None:
    """Attach the shared AppError handler to the FastAPI app."""

    @app.exception_handler(AppError)
    async def app_error_handler(
        request: Request,
        exc: AppError,
    ) -> JSONResponse:
        status_code = STATUS_MAP.get(type(exc), status.HTTP_400_BAD_REQUEST)
        return JSONResponse(
            status_code=status_code,
            content={"detail": exc.message},
        )
