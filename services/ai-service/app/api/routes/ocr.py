from __future__ import annotations

from fastapi import APIRouter

from app.services.ocr.tesseract_ocr import extract_text_from_image

router = APIRouter(tags=["ocr"])


@router.post("/ocr/extract")
def ocr_extract(payload: dict[str, object]) -> dict[str, object]:
    file_path = str(payload.get("filePath", ""))
    return extract_text_from_image(file_path)