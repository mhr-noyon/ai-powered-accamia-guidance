from __future__ import annotations


def extract_text_from_image(file_path: str) -> dict[str, object]:
    return {
        "status": "pending",
        "engine": "ocrmypdf+tesseract",
        "filePath": file_path,
        "extractedText": "",
        "confidence": 0.0,
    }