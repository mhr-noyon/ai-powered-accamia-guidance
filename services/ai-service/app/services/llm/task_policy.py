from __future__ import annotations


TASK_POLICIES: dict[str, list[str]] = {
    "rag_answer": ["gemini", "qwen"],
    "answer_feedback": ["gemini", "qwen"],
    "question_generation": ["gemini", "qwen"],
    "evaluation_feedback": ["gemini", "qwen"],
    "rewrite": ["qwen", "gemini"],
    "formatting": ["qwen", "gemini"],
}


def providers_for_task(task_type: str, routing_policy: str) -> list[str]:
    if routing_policy == "qwen_first" and task_type in {"rewrite", "formatting"}:
        return ["qwen", "gemini"]
    return TASK_POLICIES.get(task_type, ["gemini", "qwen"])