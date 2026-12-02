from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from app.clients.llm.base import LLMGenerationRequest, LLMGenerationResult
from app.clients.llm.factory import build_llm_clients
from app.core.config import Settings, settings
from app.services.llm.quota_manager import QuotaManager
from app.services.llm.task_policy import providers_for_task


@dataclass
class RouteAttempt:
    provider: str
    success: bool
    error: str | None = None


@dataclass
class LLMRouterResult:
    provider: str
    model: str
    text: str
    fallback_used: bool = False
    attempts: list[RouteAttempt] = field(default_factory=list)


class LLMRouter:
    def __init__(self, app_settings: Settings | None = None) -> None:
        self.settings = app_settings or settings
        self.clients = build_llm_clients(self.settings)
        self.quota_manager = QuotaManager(
            {
                "gemini": self.settings.gemini_daily_quota,
                "qwen": self.settings.qwen_daily_quota,
            }
        )

    def generate(
        self,
        task_type: str,
        *,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.2,
        max_output_tokens: int = 2048,
        fallback_message: str = "The model providers are temporarily unavailable. Please try again later.",
    ) -> LLMRouterResult:
        attempts: list[RouteAttempt] = []
        request = LLMGenerationRequest(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            temperature=temperature,
            max_output_tokens=max_output_tokens,
        )

        for provider_name in providers_for_task(task_type, self.settings.llm_routing_policy):
            client = self.clients.get(provider_name)
            if client is None:
                attempts.append(RouteAttempt(provider=provider_name, success=False, error="provider_not_configured"))
                continue

            if hasattr(client, "is_available") and not client.is_available():
                attempts.append(RouteAttempt(provider=provider_name, success=False, error="provider_unavailable"))
                continue

            if not self.quota_manager.can_use(provider_name):
                attempts.append(RouteAttempt(provider=provider_name, success=False, error="quota_exhausted"))
                continue

            try:
                result = client.generate(request)
                self.quota_manager.record_success(provider_name)
                attempts.append(RouteAttempt(provider=provider_name, success=True))
                return LLMRouterResult(
                    provider=result.provider,
                    model=result.model,
                    text=result.text,
                    fallback_used=False,
                    attempts=attempts,
                )
            except Exception as exc:  # pragma: no cover - provider failures are environment dependent
                attempts.append(RouteAttempt(provider=provider_name, success=False, error=str(exc)))

        return LLMRouterResult(
            provider="fallback",
            model="none",
            text=fallback_message,
            fallback_used=True,
            attempts=attempts,
        )


router = LLMRouter()