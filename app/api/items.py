from starlette.exceptions import HTTPException
from starlette.responses import JSONResponse
from starlette.routing import Route

SAMPLE_ITEMS = [
    {"id": 1, "name": "Clean Architecture Guide", "category": "backend"},
    {"id": 2, "name": "Async API Design", "category": "python"},
]


async def list_items(request):
    return JSONResponse({"items": SAMPLE_ITEMS, "count": len(SAMPLE_ITEMS)})


async def get_item(request):
    item_id = request.path_params["item_id"]
    for item in SAMPLE_ITEMS:
        if item["id"] == item_id:
            return JSONResponse(item)
    raise HTTPException(status_code=404, detail="Item not found")


routes = [
    Route("/items", list_items, methods=["GET"]),
    Route("/items/{item_id:int}", get_item, methods=["GET"]),
]
