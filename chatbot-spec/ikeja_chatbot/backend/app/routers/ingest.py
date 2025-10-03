from typing import Any, List

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class IngestRequest(BaseModel):
    source: str
    items: List[Any]


class IngestResponse(BaseModel):
    success: int


@router.post("/ingest", response_model=IngestResponse)
def ingest_endpoint(request: IngestRequest):
    # Placeholder: pretend we inserted all items
    inserted_count = len(request.items)
    return IngestResponse(success=inserted_count)
