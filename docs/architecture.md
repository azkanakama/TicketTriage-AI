# Architecture — TicketTriage AI

## System Overview

The system is a terminal-first multi-agent pipeline. There is no web layer, no dashboard, and no background daemon. Every run is a single foreground Python process that reads sample data, walks the agent chain, and writes a generated report.

## Agent Pipeline

```mermaid
flowchart LR
  step0["Ticket Loader Agent"]
  step1["Intent Classifier Agent"]
  step2["Severity Scorer Agent"]
  step3["Owner Router Agent"]
  step4["Deflection Finder Agent"]
  step5["SLA Risk Analyst Agent"]
  step6["Triage Brief Agent"]
  step0 --> step1
  step1 --> step2
  step2 --> step3
  step3 --> step4
  step4 --> step5
  step5 --> step6
```

## Data Flow

`data/` (sample inputs) -> orchestrator -> per-agent step -> `reports/generated_*.md`.

## Mock Mode

Mock mode is the default. `MIMO_API_KEY` empty and `PUBLIC_DEMO_MODE=true` short-circuit `llm_provider.build_provider` to a deterministic `MockProvider`. No network call is made.

## Future MiMo Provider Layer

The provider shim is sealed in `llm_provider.py`. Real MiMo wiring will land behind `cfg.has_real_credentials` so the public demo remains safe by construction.

## Token Tracker

`token_tracker.TokenLedger` records prompt and completion tokens per agent and renders a console table. The same ledger is used both in mock and real modes.

## Report Generation

The orchestrator returns a structured dict and a fully-rendered markdown report. The report is written to `reports/generated_<name>.md`, which is gitignored.
