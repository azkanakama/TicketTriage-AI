"""Runtime configuration loader.

Reads MIMO_* environment variables. The public demo runs with PUBLIC_DEMO_MODE=true
which short-circuits any real network call.
"""
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    api_key: str
    base_url: str
    model: str
    pro_model: str
    daily_budget: int
    public_demo_mode: bool

    @property
    def has_real_credentials(self) -> bool:
        return bool(self.api_key) and not self.public_demo_mode


def load_config() -> Config:
    return Config(
        api_key=os.getenv("MIMO_API_KEY", ""),
        base_url=os.getenv("MIMO_BASE_URL", ""),
        model=os.getenv("MIMO_MODEL", "mimo-v2.5"),
        pro_model=os.getenv("MIMO_PRO_MODEL", "mimo-v2.5-pro"),
        daily_budget=int(os.getenv("TOKEN_DAILY_BUDGET", "0") or 0),
        public_demo_mode=os.getenv("PUBLIC_DEMO_MODE", "true").lower() == "true",
    )
