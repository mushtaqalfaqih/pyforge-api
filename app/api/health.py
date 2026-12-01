from starlette.responses import JSONResponse
from starlette.routing import Route


async def root(request):
    return JSONResponse(
        {
            "project": "PyForge API",
            "version": "0.1.0",
            "status": "running",
        }
    )


async def health(request):
    return JSONResponse({"status": "ok"})


routes = [
    Route("/", root, methods=["GET"]),
    Route("/health", health, methods=["GET"]),
]
