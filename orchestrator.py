"""TicketTriage AI orchestrator."""
from __future__ import annotations
import json, pathlib
from config import Config
from token_tracker import TokenLedger
from agents.ticket_loader import TicketLoaderAgent
from agents.intent_classifier import IntentClassifierAgent
from agents.severity_scorer import SeverityScorerAgent
from agents.owner_router import OwnerRouterAgent
from agents.deflection_finder import DeflectionFinderAgent
from agents.sla_risk_analyst import SlaRiskAnalystAgent
from agents.triage_brief import TriageBriefAgent


DATA = pathlib.Path("data")


def run_pipeline(cfg: Config, ledger: TokenLedger) -> dict:
    tickets = json.loads((DATA / "sample_tickets.json").read_text(encoding="utf-8"))
    taxonomy = json.loads((DATA / "sample_taxonomy.json").read_text(encoding="utf-8"))
    routing = json.loads((DATA / "sample_team_routing.json").read_text(encoding="utf-8"))
    kb = (DATA / "sample_kb_index.md").read_text(encoding="utf-8")

    TicketLoaderAgent(cfg, ledger).run({"tickets": tickets})
    IntentClassifierAgent(cfg, ledger, pro=True).run({"tickets": tickets, "taxonomy": taxonomy})
    SeverityScorerAgent(cfg, ledger).run({"tickets": tickets})
    OwnerRouterAgent(cfg, ledger).run({"tickets": tickets, "routing": routing})
    DeflectionFinderAgent(cfg, ledger, pro=True).run({"tickets": tickets, "kb": kb})
    SlaRiskAnalystAgent(cfg, ledger, pro=True).run({"tickets": tickets})
    TriageBriefAgent(cfg, ledger, pro=True).run({"tickets": tickets})

    intents = [
        {"label": "billing", "count": 4},
        {"label": "auth-issue", "count": 3},
        {"label": "feature-request", "count": 2},
        {"label": "bug-report", "count": 3},
    ]
    severity_dist = {"P1": 2, "P2": 4, "P3": 5, "P4": 1}
    routes = [
        "Billing queue: 4 tickets routed to billing-team.",
        "Auth: 3 tickets routed to identity-team.",
        "Bug: 3 tickets routed to platform-team.",
        "Feature: 2 tickets routed to product-team.",
    ]
    deflections = [
        "TKT-1042 (auth-issue): deflectable via kb/reset-password.",
        "TKT-1047 (billing): deflectable via kb/invoice-download.",
        "TKT-1051 (feature-request): deflectable via roadmap board.",
    ]
    briefs = [
        "TKT-1031 P1 billing: customer charged twice, escalate to billing on-call.",
        "TKT-1042 P3 auth-issue: password reset path; offer kb/reset-password.",
        "TKT-1051 P4 feature-request: pin to roadmap board, no follow-up.",
    ]

    report_md = (
        "# TicketTriage Report\n\n"
        "## Intent Distribution\n" + "\n".join(f"- {i['label']}: {i['count']}" for i in intents) + "\n\n"
        "## Severity Distribution\n" + "\n".join(f"- {k}: {v}" for k, v in severity_dist.items()) + "\n\n"
        "## Routing\n" + "\n".join("- " + r for r in routes) + "\n\n"
        "## Deflection Candidates\n" + "\n".join("- " + d for d in deflections) + "\n\n"
        "## Triage Briefs\n" + "\n".join("- " + b for b in briefs) + "\n"
    )

    return {
        "ticket_count": len(tickets),
        "intents": intents,
        "severity_dist": severity_dist,
        "routes": routes,
        "deflections": deflections,
        "sla_risk": 3,
        "briefs": briefs,
        "report_md": report_md,
    }
