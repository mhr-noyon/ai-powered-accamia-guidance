from __future__ import annotations

from app.services.evaluation.text_evaluator import evaluate_typed


def evaluate_image(payload: dict[str, object]) -> dict[str, object]:
    extracted_text = str(payload.get("extractedText", "")).strip()
    result = evaluate_typed({**payload, "answer": extracted_text})
    result["sourceType"] = "image"
    result["confidence"] = min(float(result.get("confidence", 0.5)), 0.75)
    return result