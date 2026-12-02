from __future__ import annotations

from fastapi import APIRouter

from app.services.asr.whisper_service import transcribe_audio

router = APIRouter(tags=["asr"])


@router.post("/asr/transcribe")
def asr_transcribe(payload: dict[str, object]) -> dict[str, object]:
    file_path = str(payload.get("filePath", ""))
    return transcribe_audio(file_path)