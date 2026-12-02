from __future__ import annotations

from app.services.llm.router import router
from app.services.rag.prompt_builder import build_rag_prompt


def answer_question(payload: dict[str, object]) -> dict[str, object]:
    scope = {
        "classLevel": payload.get("classLevel"),
        "subjectId": payload.get("subjectId"),
        "medium": payload.get("medium"),
        "chapterId": payload.get("chapterId"),
        "topic": payload.get("topic"),
    }
    retrieved_chunks = list(payload.get("contextChunks") or [])
    question = str(payload.get("question", "")).strip()
    system_prompt, user_prompt = build_rag_prompt(scope, question, retrieved_chunks)
    result = router.generate(
        "rag_answer",
        system_prompt=system_prompt,
        user_prompt=user_prompt,
        fallback_message="I could not reach a remote model provider. Please retry in a moment.",
    )

    references = [
        {
            "source": chunk.get("source", "Unknown"),
            "page": chunk.get("pageNumber"),
            "chapter": chunk.get("chapter"),
        }
        for chunk in retrieved_chunks[:5]
    ]

    return {
        "answer": result.text,
        "provider": result.provider,
        "model": result.model,
        "fallbackUsed": result.fallback_used,
        "references": references,
        "confidence": 0.75 if not result.fallback_used else 0.35,
        "attempts": [attempt.__dict__ for attempt in result.attempts],
    }