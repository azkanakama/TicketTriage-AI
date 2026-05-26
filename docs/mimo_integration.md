# MiMo Integration — TicketTriage AI

## MiMo V2.5 Role

Used for high-throughput extraction and structural classification stages: agent steps that take a fixed-shape input and produce a fixed-shape output.

## MiMo V2.5 Pro Role

Used for long-context synthesis, judgment, and final summary stages. These are the agents marked `pro=True` in `orchestrator.py`.

## Mock Mode

The public demo never makes a real API call. `llm_provider.MockProvider` returns a deterministic shape so screenshots are reproducible.

## .env API Key Handling

`.env` is gitignored. Only `.env.example` is committed, with empty values:

```
MIMO_API_KEY=
MIMO_BASE_URL=
MIMO_MODEL=mimo-v2.5
MIMO_PRO_MODEL=mimo-v2.5-pro
TOKEN_DAILY_BUDGET=
PUBLIC_DEMO_MODE=true
```

## Local / Server-Side Only

Real MiMo calls happen server-side from the operator's machine. The repo never ships with a key. There is no client-bundled key path.

## No Public Key Exposure

The provider shim refuses to log the API key. `secret_scan.sh` is run before every push and fails closed on high-confidence secret patterns.
