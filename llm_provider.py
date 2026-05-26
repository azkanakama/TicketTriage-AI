"""LLM provider shim.

Public demo mode never makes a real network call. The real MiMo provider is
left as a sealed branch behind has_real_credentials so that no key can be
exfiltrated through this module path.
"""
from __future__ import annotations
from dataclasses import dataclass
from config import Config


@dataclass
class LLMResponse:
    text: str
    prompt_tokens: int
    completion_tokens: int
    model: str


class MockProvider:
    """Deterministic local provider for the public demo."""

    def __init__(self, model: str):
        self.model = model

    def complete(self, prompt: str, *, max_tokens: int = 256) -> LLMResponse:
        # Mock output is intentionally deterministic.
        text = f"[mock:{self.model}] {prompt[:80]}"
        return LLMResponse(
            text=text,
            prompt_tokens=max(8, len(prompt) // 4),
            completion_tokens=max(8, max_tokens // 4),
            model=self.model,
        )


def build_provider(cfg: Config, *, pro: bool = False) -> MockProvider:
    model = cfg.pro_model if pro else cfg.model
    if not cfg.has_real_credentials:
        return MockProvider(model)
    # Real MiMo provider would be wired here. Sealed for public demo.
    return MockProvider(model)
