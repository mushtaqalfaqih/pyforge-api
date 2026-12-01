from starlette.exceptions import HTTPException as StarletteHTTPException
from starlette.responses import JSONResponse

from app.api.health import routes as health_routes
from app.api.items import routes as item_routes

routes = [*health_routes, *item_routes]


def _format_error(status_code: int, detail: object) -> JSONResponse:
    return JSONResponse(
        {"error": {"status_code": status_code, "detail": detail}},
        status_code=status_code,
    )


async def _starlette_http_exception(request, exc: StarletteHTTPException) -> JSONResponse:
    return _format_error(exc.status_code, exc.detail)


async def _starlette_not_found(request, exc) -> JSONResponse:
    return _format_error(404, "Not found")


try:
    from fastapi import FastAPI
    from fastapi.exceptions import HTTPException as FastAPIHTTPException
    from fastapi.exceptions import RequestValidationError

    app = FastAPI(title="PyForge API", version="0.1.0")
    for route in routes:
        app.add_route(
            route.path,
            route.endpoint,
            methods=list(route.methods or ["GET"]),
        )

    @app.exception_handler(FastAPIHTTPException)
    async def fastapi_http_exception_handler(request, exc: FastAPIHTTPException):
        return _format_error(exc.status_code, exc.detail)

    @app.exception_handler(RequestValidationError)
    async def fastapi_validation_exception_handler(request, exc: RequestValidationError):
        return _format_error(400, exc.errors())

except ImportError:
    from starlette.applications import Starlette

    exception_handlers = {
        StarletteHTTPException: _starlette_http_exception,
        404: _starlette_not_found,
    }
    app = Starlette(routes=routes, exception_handlers=exception_handlers)
