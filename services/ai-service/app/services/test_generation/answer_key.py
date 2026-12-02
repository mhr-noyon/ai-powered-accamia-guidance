from __future__ import annotations


def build_answer_key(questions: list[dict[str, object]]) -> list[dict[str, object]]:
    answer_key: list[dict[str, object]] = []
    for question in questions:
        answer_key.append(
            {
                "questionId": question.get("id"),
                "answer": question.get("expectedAnswer", ""),
                "marks": question.get("marks", 1),
            }
        )
    return answer_key