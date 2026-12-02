from __future__ import annotations

from uuid import uuid4

from app.services.evaluation.rubric_builder import build_rubric
from app.services.llm.router import router
from app.services.test_generation.answer_key import build_answer_key


def generate_test(payload: dict[str, object]) -> dict[str, object]:
    question_count = int(payload.get("questionCount", 10))
    difficulty = str(payload.get("difficulty", "medium"))
    question_types = list(payload.get("questionTypes") or ["mcq", "short"])
    rubric_points = build_rubric(question_count, difficulty)

    prompt = (
        "Generate a curriculum-scoped test in JSON with question text, marks, expected answer, "
        "and concise language. Keep it aligned with the requested class, subject, chapter, topic, medium, and difficulty."
    )
    generation = router.generate(
        "question_generation",
        system_prompt="You generate exam questions for school students.",
        user_prompt=f"Request: {payload}\nRubric hints: {rubric_points}\nQuestion types: {question_types}\n{prompt}",
        fallback_message="Using local template generation because remote providers are unavailable.",
    )

    questions = [
        {
            "id": index + 1,
            "type": question_types[index % len(question_types)],
            "prompt": f"Question {index + 1} for {payload.get('subjectId')}",
            "marks": 1 if question_types[index % len(question_types)] == "mcq" else 2,
            "expectedAnswer": "",
        }
        for index in range(question_count)
    ]

    return {
        "testId": str(uuid4()),
        "provider": generation.provider,
        "model": generation.model,
        "fallbackUsed": generation.fallback_used,
        "status": "generated",
        "difficulty": difficulty,
        "questionCount": question_count,
        "questions": questions,
        "answerKey": build_answer_key(questions),
        "rubric": rubric_points,
        "rawModelOutput": generation.text,
    }