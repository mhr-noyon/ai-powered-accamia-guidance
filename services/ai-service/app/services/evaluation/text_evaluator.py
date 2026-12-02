from __future__ import annotations

from app.services.evaluation.feedback import build_feedback
from app.services.evaluation.rubric_builder import build_rubric
from app.services.evaluation.scoring import score_coverage
from app.services.llm.router import router


def evaluate_typed(payload: dict[str, object]) -> dict[str, object]:
    rubric_points = build_rubric(payload)
    student_answer = str(payload.get("answer", "")).strip()
    score, covered, missing = score_coverage(rubric_points, student_answer)

    feedback_prompt = (
        "You are a strict but fair examiner. Review the answer, missing points, and mistakes. "
        "Return short feedback and improvement suggestions in simple language."
    )
    feedback_payload = {
        "answer": student_answer,
        "expected": rubric_points,
        "covered": covered,
        "missing": missing,
    }
    feedback_result = router.generate(
        "evaluation_feedback",
        system_prompt=feedback_prompt,
        user_prompt=str(feedback_payload),
        fallback_message=build_feedback(missing, [], ["Revise the chapter summary and key definitions."]),
    )

    return {
        "score": score,
        "maxMarks": 10,
        "confidence": 0.8 if rubric_points else 0.55,
        "missingPoints": missing,
        "coveredPoints": covered,
        "mistakes": [],
        "feedback": feedback_result.text,
        "fallbackUsed": feedback_result.fallback_used,
        "provider": feedback_result.provider,
    }