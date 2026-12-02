from __future__ import annotations

from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.services.evaluation.image_evaluator import evaluate_image
from app.services.evaluation.text_evaluator import evaluate_typed
from app.services.evaluation.voice_evaluator import evaluate_voice

router = APIRouter(tags=["evaluation"])


class TextEvaluationRequest(BaseModel):
    questionId: int
    questionType: str
    classLevel: int = Field(ge=6, le=10)
    subjectId: int
    medium: str
    chapterId: int | None = None
    answer: str
    rubric: list[str] | None = None
    expectedConcepts: list[str] | None = None
    expectedAnswer: str | None = None


class MediaEvaluationRequest(BaseModel):
    filePath: str
    questionId: int | None = None
    questionType: str | None = None
    classLevel: int | None = None
    subjectId: int | None = None
    medium: str | None = None
    chapterId: int | None = None
    rubric: list[str] | None = None
    expectedConcepts: list[str] | None = None
    expectedAnswer: str | None = None
    extractedText: str | None = None
    transcript: str | None = None


@router.post("/evaluation/text")
def evaluation_text(body: TextEvaluationRequest) -> dict[str, object]:
    return evaluate_typed(body.model_dump())


@router.post("/evaluation/image")
def evaluation_image(body: MediaEvaluationRequest) -> dict[str, object]:
    return evaluate_image(body.model_dump())


@router.post("/evaluation/voice")
def evaluation_voice(body: MediaEvaluationRequest) -> dict[str, object]:
    return evaluate_voice(body.model_dump())