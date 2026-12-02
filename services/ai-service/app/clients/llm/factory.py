from __future__ import annotations

from app.clients.llm.gemini_client import GeminiClient
from app.clients.llm.qwen_client import QwenClient
from app.core.config import Settings


def build_llm_clients(settings: Settings) -> dict[str, object]:
    return {
        "gemini": GeminiClient(settings=settings),
        "qwen": QwenClient(settings=settings),
    }