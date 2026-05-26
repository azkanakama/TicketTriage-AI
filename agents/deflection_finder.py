"""Deflection Finder Agent.

Surfaces docs or self-serve answers that could deflect the ticket.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any
from llm_provider import build_provider, LLMResponse
from token_tracker import TokenLedger
from config import Config


@dataclass
class AgentResult:
    name: str
    findings: dict
    used_pro: bool


class DeflectionFinderAgent:
    name = "Deflection Finder Agent"

    def __init__(self, cfg: Config, ledger: TokenLedger, *, pro: bool = False):
        self.cfg = cfg
        self.ledger = ledger
        self.pro = pro
        self.provider = build_provider(cfg, pro=pro)

    def run(self, payload: Any) -> AgentResult:
        """Deterministic mock execution; real MiMo call is sealed in provider."""
        prompt = f"role:{self.name} payload_keys:{list(payload.keys()) if isinstance(payload, dict) else type(payload).__name__}"
        resp: LLMResponse = self.provider.complete(prompt, max_tokens=320)
        self.ledger.record("deflection_finder", resp.prompt_tokens, resp.completion_tokens)
        findings = self._analyze(payload)
        return AgentResult(name=self.name, findings=findings, used_pro=self.pro)

    def _analyze(self, payload: Any) -> dict:
        # The interesting per-domain logic lives in main.py / orchestrator.py
        # so that the public demo stays self-contained and inspectable.
        return {"agent": self.name, "ok": True}
