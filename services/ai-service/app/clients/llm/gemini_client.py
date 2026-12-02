from __future__ import annotations

from dataclasses import dataclass

import httpx

from app.clients.llm.base import LLMGenerationRequest, LLMGenerationResult
from app.core.config import Settings


@dataclass(slots=True)
class GeminiClient:
    settings: Settings

    name: str = "gemini"

    def is_available(self) -> bool:
        return bool(self.settings.gemini_api_key)

    def generate(self, request: LLMGenerationRequest) -> LLMGenerationResult:
        if not self.is_available():
            raise RuntimeError("Gemini API key is not configured")

        endpoint = (
            f"{self.settings.gemini_base_url}/models/{self.settings.gemini_model}:generateContent"
            f"?key={self.settings.gemini_api_key}"
        )
        payload = {
            "contents": [
                {
                    "role": "user",
                    "parts": [
                        {"text": f"{request.system_prompt}\n\n{request.user_prompt}".strip()},
                    ],
                }
            ],
            "generationConfig": {
                "temperature": request.temperature,
                "maxOutputTokens": request.max_output_tokens,
            },
        }

        response = httpx.post(endpoint, json=payload, timeout=self.settings.llm_request_timeout_seconds)
        response.raise_for_status()
        data = response.json()
        text = data["candidates"][0]["content"]["parts"][0].get("text", "").strip()
        return LLMGenerationResult(provider=self.name, model=self.settings.gemini_model, text=text)