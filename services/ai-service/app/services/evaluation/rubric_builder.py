from __future__ import annotations


def build_rubric(payload: dict[str, object]) -> list[str]:
    rubric = payload.get("rubric")
    if isinstance(rubric, list) and rubric:
        return [str(item) for item in rubric]

    expected = payload.get("expectedConcepts")
    if isinstance(expected, list):
        return [str(item) for item in expected]

    answer_key = payload.get("expectedAnswer")
    if isinstance(answer_key, str) and answer_key.strip():
        return [segment.strip() for segment in answer_key.split(".") if segment.strip()]

    return []