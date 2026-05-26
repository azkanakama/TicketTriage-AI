# TicketTriage AI

[![Status](https://img.shields.io/badge/status-public%20demo-blue)](.)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](.)
[![Mode](https://img.shields.io/badge/mode-mock--first-orange)](docs/mimo_integration.md)

> MiMo-powered terminal-first multi-agent support ticket triage.

## Core Problem

Support teams burn cycles re-reading the same kinds of tickets, mis-routing severity, and missing SLA risk. TicketTriage AI turns raw ticket text into structured intent, severity, ownership, and deflection signals that a human can review before acting.

## Why MiMo

TicketTriage AI is built around the MiMo V2.5 / V2.5 Pro family. The pipeline routes long-context tasks (multi-source synthesis, planning, judgment) to MiMo V2.5 Pro, and high-frequency structural extraction to MiMo V2.5. The terminal-first design keeps every agent inspectable: every step is observable in the console and on disk before any production wiring.

## Multi-Agent Pipeline

1. **Ticket Loader Agent** — Loads and normalizes raw support ticket records and metadata.
2. **Intent Classifier Agent** — Classifies the user's intent into a small fixed taxonomy.
3. **Severity Scorer Agent** — Scores ticket severity with reason codes.
4. **Owner Router Agent** — Routes the ticket to the right team or queue.
5. **Deflection Finder Agent** — Surfaces docs or self-serve answers that could deflect the ticket.
6. **SLA Risk Analyst Agent** — Estimates SLA breach risk and recommends escalation.
7. **Triage Brief Agent** — Composes a per-ticket triage brief for the on-call agent.

A `Token Usage Tracker` records prompt and completion tokens per agent and prints a per-run ledger.

## Terminal Demo

```bash
python3 main.py
```

The demo runs in mock mode by default — no real API key required. Output is shaped for clear screenshot proof: project header, per-agent step, domain-specific findings, final summary, report path, token usage, and a safety note.

## Token Consumption Model

| Scope | Tokens |
|------|-------:|
| Daily | 36,000,000 |
| Monthly | 1,080,000,000 |
| Support-Org scale | 4,000,000,000+ |

See [`docs/token_consumption.md`](docs/token_consumption.md) for the per-agent breakdown and why standard allocations may be insufficient at scale.

## Sample Reports

- `reports/sample_intent_report.md`
- `reports/sample_severity_report.md`
- `reports/sample_routing_report.md`
- `reports/sample_sla_risk_memo.md`
- `reports/sample_triage_brief.md`

## Sample Data

- `data/sample_tickets.json`
- `data/sample_taxonomy.json`
- `data/sample_team_routing.json`
- `data/sample_kb_index.md`

## Safety

- No credentials are required to run the public demo.
- No `.env` files are committed.
- No destructive autonomous actions are taken.
- Output is research support and assistant-grade analysis, not professional, legal, or financial advice.
- All demo data is mock data.

See [`docs/safety.md`](docs/safety.md).

## Quick Start

```bash
git clone https://github.com/azkanakama/TicketTriage-AI.git
cd TicketTriage-AI
cp .env.example .env   # leave MIMO_API_KEY blank to keep mock mode
python3 main.py
bash scripts/secret_scan.sh
```

## Proof Materials

Recommended captures for submission:

1. GitHub repo root.
2. `python3 main.py` terminal output.
3. Token usage block / `docs/token_consumption.md`.
4. A generated sample report from `reports/`.
5. `bash scripts/secret_scan.sh` passing.

## Roadmap

- **Phase 1** — Terminal demo and sample reports (this repo).
- **Phase 2** — Real MiMo API integration.
- **Phase 3** — Workspace and team usage.
- **Phase 4** — Scale and plugin ecosystem.

See [`docs/roadmap.md`](docs/roadmap.md).

## License

MIT — see [LICENSE](LICENSE).
