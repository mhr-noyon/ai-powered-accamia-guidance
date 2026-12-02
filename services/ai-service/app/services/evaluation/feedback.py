from __future__ import annotations


def build_feedback(missing_points: list[str], mistakes: list[str], suggestions: list[str]) -> str:
    parts: list[str] = []
    if missing_points:
        parts.append("Missing points: " + ", ".join(missing_points))
    if mistakes:
        parts.append("Mistakes: " + ", ".join(mistakes))
    if suggestions:
        parts.append("Improve by: " + ", ".join(suggestions))
    return " ".join(parts) or "Good attempt."