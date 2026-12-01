try:
    from fastapi import FastAPI
    from fastapi.responses import JSONResponse

    app = FastAPI(title="PyForge API", version="0.1.0")

    @app.get("/")
    async def root():
        return {"project": "PyForge API", "version": "0.1.0", "status": "running"}

    @app.get("/health")
    async def health():
        return {"status": "ok"}

except ImportError:
    from starlette.applications import Starlette
    from starlette.responses import JSONResponse
    from starlette.routing import Route

    async def root(request):
        return JSONResponse({"project": "PyForge API", "version": "0.1.0", "status": "running"})

    async def health(request):
        return JSONResponse({"status": "ok"})

    app = Starlette(
        routes=[
            Route("/", root),
            Route("/health", health),
        ]
    )
