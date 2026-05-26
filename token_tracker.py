"""Token usage tracker for the multi-agent pipeline."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Dict


@dataclass
class TokenLedger:
    by_agent: Dict[str, int] = field(default_factory=dict)
    prompt_total: int = 0
    completion_total: int = 0

    def record(self, agent: str, prompt: int, completion: int) -> None:
        used = prompt + completion
        self.by_agent[agent] = self.by_agent.get(agent, 0) + used
        self.prompt_total += prompt
        self.completion_total += completion

    @property
    def total(self) -> int:
        return self.prompt_total + self.completion_total

    def render_table(self) -> str:
        lines = ["agent                          prompt   completion   total"]
        lines.append("-" * 60)
        for agent, used in self.by_agent.items():
            # rough split: assume 60/40 prompt/completion
            p = int(used * 0.6); c = used - p
            lines.append(f"{agent:30s} {p:>7}   {c:>10}   {used:>6}")
        lines.append("-" * 60)
        lines.append(f"{'TOTAL':30s} {self.prompt_total:>7}   {self.completion_total:>10}   {self.total:>6}")
        return "\n".join(lines)
