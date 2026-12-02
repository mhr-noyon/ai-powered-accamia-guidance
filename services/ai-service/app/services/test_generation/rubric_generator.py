from __future__ import annotations


def build_rubric(question_count: int, difficulty: str) -> list[str]:
    base_points = [
        "Correct concept identification",
        "Curriculum alignment",
        "Clear explanation",
    ]
    if difficulty == "hard":
        base_points.append("Application and reasoning")
    if question_count > 5:
        base_points.append("Conciseness and completeness")
    return base_points