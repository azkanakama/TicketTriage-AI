"""TicketTriage AI — terminal demo entrypoint."""
from __future__ import annotations
import sys, pathlib
from config import load_config
from token_tracker import TokenLedger
from orchestrator import run_pipeline


BANNER = r"""
=====================================================
 TicketTriage AI  -  support ticket triage
=====================================================
"""


def main() -> int:
    cfg = load_config()
    print(BANNER)
    print(f"Mock Mode: {'ON' if not cfg.has_real_credentials else 'OFF'}  (no real API key required)")
    print(f"Model     : {cfg.model}")
    print(f"Pro Model : {cfg.pro_model}")
    print()

    ledger = TokenLedger()
    result = run_pipeline(cfg, ledger)

    print(f"Tickets ingested      : {result['ticket_count']}")
    print(f"Intent labels         : {len(result['intents'])}")
    for i in result['intents']:
        print(f"  - {i['label']}: {i['count']}")
    print(f"Severity distribution : {result['severity_dist']}")
    print(f"Routing decisions     : {len(result['routes'])}")
    for r in result['routes']:
        print(f"  - {r}")
    print(f"Deflection candidates : {len(result['deflections'])}")
    for d in result['deflections']:
        print(f"  - {d}")
    print(f"SLA risk score        : {result['sla_risk']} / 5")
    print()
    print("---- Triage briefs (preview) ----")
    for b in result['briefs'][:3]:
        print(f"  * {b}")
    print()

    print("---- Token usage ----")
    print(ledger.render_table())
    print()

    out_dir = pathlib.Path("reports"); out_dir.mkdir(exist_ok=True)
    out_path = out_dir / "generated_triage_brief.md"
    out_path.write_text(result['report_md'], encoding="utf-8")
    print(f"Report saved: {out_path}")

    print()
    print("Safety: mock data only. No autonomous routing taken. Human review required.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
