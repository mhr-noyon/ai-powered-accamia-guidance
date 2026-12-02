from __future__ import annotations

from app.services.evaluation.text_evaluator import evaluate_typed


def evaluate_voice(payload: dict[str, object]) -> dict[str, object]:
    transcript = str(payload.get("transcript", "")).strip()
    result = evaluate_typed({**payload, "answer": transcript})
    result["sourceType"] = "voice"
    result["transcript"] = transcript
    return result