from __future__ import annotations


def run_ingestion_pipeline(payload: dict[str, object]) -> dict[str, object]:
    return {
        "status": "queued",
        "filePath": payload.get("filePath"),
        "classLevel": payload.get("classLevel"),
        "subjectId": payload.get("subjectId"),
        "medium": payload.get("medium"),
        "chapterId": payload.get("chapterId"),
        "topic": payload.get("topic"),
        "next": ["detect_pdf_type", "ocr_if_needed", "extract_text", "clean", "chunk", "embed", "index"],
    }