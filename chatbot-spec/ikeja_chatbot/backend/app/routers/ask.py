from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()


class AskRequest(BaseModel):
    question: str


class AskResponse(BaseModel):
    answer: str
    sources: list | None = None


@router.post("/ask", response_model=AskResponse)
def ask_endpoint(request: AskRequest):
    if not request.question:
        raise HTTPException(status_code=400, detail="question is required")

    # Try to use the migrated external pipeline if present
    try:
        from backend.external_qdrant.ask import ask_pipeline
    except Exception:
        ask_pipeline = None

    if ask_pipeline is None:
        # Fallback: echo placeholder
        answer_text = f"You asked: {request.question}"
        return AskResponse(answer=answer_text, sources=None)

    result = ask_pipeline(request.question, top_k=5)
    return AskResponse(
        answer=result.get("answer", ""), sources=result.get("sources", [])
    )
