from __future__ import annotations


def build_rag_prompt(scope: dict[str, object], question: str, context_chunks: list[dict[str, object]]) -> tuple[str, str]:
    system_prompt = (
        "You are a curriculum-scoped tutor for Bangla Medium and English Medium students. "
        "Answer only from the provided context. If the context is insufficient, say so clearly."
    )
    scope_lines = [
        f"class: {scope.get('classLevel')}",
        f"subject: {scope.get('subjectId')}",
        f"medium: {scope.get('medium')}",
        f"chapter: {scope.get('chapterId', 'any')}",
        f"topic: {scope.get('topic', 'any')}",
    ]
    context_text = "\n\n".join(
        f"[Source {index + 1}] {chunk.get('content', '')}\nMetadata: {chunk.get('metadata', {})}"
        for index, chunk in enumerate(context_chunks)
    )
    user_prompt = (
        "Scope:\n"
        + "\n".join(scope_lines)
        + "\n\nQuestion:\n"
        + question
        + "\n\nContext:\n"
        + (context_text or "No retrieved context was provided.")
        + "\n\nReturn a concise, student-friendly answer with citations when available."
    )
    return system_prompt, user_prompt