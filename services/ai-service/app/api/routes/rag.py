from __future__ import annotations

from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.services.rag.answer_generator import answer_question

router = APIRouter(tags=["rag"])


class RagAnswerRequest(BaseModel):
    classLevel: int = Field(ge=6, le=10)
    subjectId: int
    medium: str
    chapterId: int | None = None
    topic: str | None = None
    question: str
    contextChunks: list[dict[str, object]] | None = None


@router.post("/rag/answer")
def rag_answer(body: RagAnswerRequest) -> dict[str, object]:
    return answer_question(body.model_dump())