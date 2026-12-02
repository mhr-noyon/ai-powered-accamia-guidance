from __future__ import annotations

from fastapi import APIRouter

router = APIRouter(tags=["embeddings"])


@router.post("/embeddings/build")
def build_embeddings(payload: dict[str, object]) -> dict[str, object]:
    return {"status": "queued", "payload": payload}