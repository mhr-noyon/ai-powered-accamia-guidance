from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date


@dataclass
class ProviderQuota:
    daily_limit: int
    used_today: int = 0
    updated_on: date = field(default_factory=date.today)


class QuotaManager:
    def __init__(self, limits: dict[str, int]) -> None:
        self._limits = limits
        self._quotas = {name: ProviderQuota(daily_limit=limit) for name, limit in limits.items()}

    def can_use(self, provider: str) -> bool:
        quota = self._quotas.get(provider)
        if quota is None:
            return True
        if quota.updated_on != date.today():
            quota.updated_on = date.today()
            quota.used_today = 0
        return quota.used_today < quota.daily_limit

    def record_success(self, provider: str) -> None:
        quota = self._quotas.get(provider)
        if quota is None:
            return
        if quota.updated_on != date.today():
            quota.updated_on = date.today()
            quota.used_today = 0
        quota.used_today += 1