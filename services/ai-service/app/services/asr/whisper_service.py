from __future__ import annotations


def transcribe_audio(file_path: str) -> dict[str, object]:
    return {
        "status": "pending",
        "engine": "faster-whisper",
        "filePath": file_path,
        "transcript": "",
        "confidence": 0.0,
    }