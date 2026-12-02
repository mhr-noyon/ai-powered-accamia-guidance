from __future__ import annotations

from dataclasses import dataclass

import httpx

from app.clients.llm.base import LLMGenerationRequest, LLMGenerationResult
from app.core.config import Settings


@dataclass(slots=True)
class QwenClient:
    settings: Settings

    name: str = "qwen"

    def is_available(self) -> bool:
        return bool(self.settings.qwen_api_key)

    def generate(self, request: LLMGenerationRequest) -> LLMGenerationResult:
        if not self.is_available():
            raise RuntimeError("Qwen API key is not configured")

        endpoint = f"{self.settings.qwen_base_url.rstrip('/')}/chat/completions"
        payload = {
            "model": self.settings.qwen_model,
            "messages": [
                {"role": "system", "content": request.system_prompt},
                {"role": "user", "content": request.user_prompt},
            ],
            "temperature": request.temperature,
            "max_tokens": request.max_output_tokens,
        }
        headers = {"Authorization": f"Bearer {self.settings.qwen_api_key}"}

        response = httpx.post(
            endpoint,
            json=payload,
            headers=headers,
            timeout=self.settings.llm_request_timeout_seconds,
        )
        response.raise_for_status()
        data = response.json()
        text = data["choices"][0]["message"]["content"].strip()
        return LLMGenerationResult(provider=self.name, model=self.settings.qwen_model, text=text)