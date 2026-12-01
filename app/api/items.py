from starlette.exceptions import HTTPException
from starlette.responses import JSONResponse
from starlette.routing import Route

from app.services.items_service import items_service


async def list_items(request):
    items = items_service.list_items()
    return JSONResponse({"items": items, "count": len(items)})


async def get_item(request):
    item_id = request.path_params["item_id"]
    item = items_service.get_item_by_id(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return JSONResponse(item)


routes = [
    Route("/items", list_items, methods=["GET"]),
    Route("/items/{item_id:int}", get_item, methods=["GET"]),
]
