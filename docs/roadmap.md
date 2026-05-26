# Roadmap — TicketTriage AI

## Phase 1 — Terminal demo and sample reports

- Ship the terminal-first multi-agent pipeline.
- Provide sample data and sample reports.
- Provide deterministic mock mode.

## Phase 2 — Real MiMo API integration

- Wire `llm_provider.build_provider` to MiMo V2.5 / V2.5 Pro.
- Add retry, rate-limit handling, and structured logs (no secrets).
- Add a budget gate based on `TOKEN_DAILY_BUDGET`.

## Phase 3 — Workspace / team usage

- Multi-tenant configuration.
- Per-team token ledgers and quotas.
- Optional CLI flags for selective agent reruns.

## Phase 4 — Scale and plugin ecosystem

- Pluggable agent registry for support tickets extensions.
- Connectors to support tickets-specific systems of record.
- Per-organization rollups and audit trails.
