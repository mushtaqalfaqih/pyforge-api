import json

from starlette.exceptions import HTTPException
from starlette.responses import JSONResponse, Response
from starlette.routing import Route

from app.services.items_service import items_service


def _parse_optional_int(raw_value, field_name: str):
    if raw_value is None:
        return None
    try:
        return int(raw_value)
    except ValueError as exc:
        raise HTTPException(
            status_code=400, detail=f"Query parameter '{field_name}' must be an integer"
        ) from exc


async def list_items(request):
    category = request.query_params.get("category")
    q = request.query_params.get("q")
    sort_by = request.query_params.get("sort_by", "id")
    order = request.query_params.get("order", "asc")
    offset_raw = request.query_params.get("offset", "0")
    limit_raw = request.query_params.get("limit")

    offset = _parse_optional_int(offset_raw, "offset")
    limit = _parse_optional_int(limit_raw, "limit")

    try:
        items = items_service.list_items(
            category=category,
            q=q,
            sort_by=sort_by,
            order=order,
            offset=offset,
            limit=limit,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return JSONResponse({"items": items, "count": len(items)})


async def get_item(request):
    item_id = request.path_params["item_id"]
    item = items_service.get_item_by_id(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return JSONResponse(item)


async def create_item(request):
    try:
        payload = await request.json()
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="Invalid JSON payload")

    if not isinstance(payload, dict):
        raise HTTPException(status_code=400, detail="Payload must be a JSON object")

    name = payload.get("name")
    category = payload.get("category")

    if not isinstance(name, str) or not name.strip():
        raise HTTPException(status_code=400, detail="Field 'name' must be a non-empty string")
    if not isinstance(category, str) or not category.strip():
        raise HTTPException(status_code=400, detail="Field 'category' must be a non-empty string")

    created = items_service.create_item(name=name.strip(), category=category.strip())
    return JSONResponse(created, status_code=201)


async def update_item(request):
    item_id = request.path_params["item_id"]
    try:
        payload = await request.json()
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="Invalid JSON payload")

    if not isinstance(payload, dict):
        raise HTTPException(status_code=400, detail="Payload must be a JSON object")

    name = payload.get("name")
    category = payload.get("category")

    if not isinstance(name, str) or not name.strip():
        raise HTTPException(status_code=400, detail="Field 'name' must be a non-empty string")
    if not isinstance(category, str) or not category.strip():
        raise HTTPException(status_code=400, detail="Field 'category' must be a non-empty string")

    updated = items_service.update_item(
        item_id=item_id, name=name.strip(), category=category.strip()
    )
    if updated is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return JSONResponse(updated)


async def delete_item(request):
    item_id = request.path_params["item_id"]
    deleted = items_service.delete_item(item_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Item not found")
    return Response(status_code=204)


routes = [
    Route("/items", list_items, methods=["GET"]),
    Route("/items", create_item, methods=["POST"]),
    Route("/items/{item_id:int}", get_item, methods=["GET"]),
    Route("/items/{item_id:int}", update_item, methods=["PUT"]),
    Route("/items/{item_id:int}", delete_item, methods=["DELETE"]),
]
