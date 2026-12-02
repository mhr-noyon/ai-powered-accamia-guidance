from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass(slots=True)
class LLMGenerationRequest:
    system_prompt: str
    user_prompt: str
    temperature: float = 0.2
    max_output_tokens: int = 2048


@dataclass(slots=True)
class LLMGenerationResult:
    provider: str
    model: str
    text: str


class LLMProvider(Protocol):
    name: str

    def is_available(self) -> bool:
        ...

    def generate(self, request: LLMGenerationRequest) -> LLMGenerationResult:
        ...