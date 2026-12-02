from __future__ import annotations

from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.services.test_generation.generator import generate_test

router = APIRouter(tags=["test_generation"])


class TestGenerationRequest(BaseModel):
    classLevel: int = Field(ge=6, le=10)
    subjectId: int
    medium: str
    chapterId: int | None = None
    topic: str | None = None
    difficulty: str
    questionCount: int = Field(ge=1, le=50)
    questionTypes: list[str]


@router.post("/tests/generate")
def generate_tests(body: TestGenerationRequest) -> dict[str, object]:
    return generate_test(body.model_dump())