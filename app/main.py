from app.api.health import routes

try:
    from fastapi import FastAPI

    app = FastAPI(title="PyForge API", version="0.1.0")
    for route in routes:
        app.add_route(route.path, route.endpoint, methods=list(route.methods or ["GET"]))

except ImportError:
    from starlette.applications import Starlette

    app = Starlette(routes=routes)
