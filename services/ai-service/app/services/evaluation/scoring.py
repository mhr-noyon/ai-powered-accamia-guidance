from __future__ import annotations


def score_coverage(expected_points: list[str], answer_text: str) -> tuple[float, list[str], list[str]]:
    normalized_answer = answer_text.lower()
    covered: list[str] = []
    missing: list[str] = []

    for point in expected_points:
        if point.lower() in normalized_answer:
            covered.append(point)
        else:
            missing.append(point)

    if not expected_points:
        return 0.5, covered, missing

    score = round((len(covered) / len(expected_points)) * 10, 1)
    return score, covered, missing