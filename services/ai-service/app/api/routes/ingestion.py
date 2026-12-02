from __future__ import annotations

from fastapi import APIRouter
from pydantic import BaseModel

from app.services.ingestion.pipeline import run_ingestion_pipeline

router = APIRouter(tags=["ingestion"])


class IngestionRequest(BaseModel):
    filePath: str
    classLevel: int
    subjectId: int
    medium: str
    chapterId: int | None = None
    topic: str | None = None
    sourceType: str | None = None
    bookName: str | None = None


@router.post("/ingestion/run")
def run_ingestion(body: IngestionRequest) -> dict[str, object]:
    return run_ingestion_pipeline(body.model_dump())


@router.get("/ingestion/status")
def ingestion_status() -> dict[str, object]:
    return {"status": "idle", "jobs": []}