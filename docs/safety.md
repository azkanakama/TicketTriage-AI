# Safety — TicketTriage AI

- **No credentials required.** The public demo runs without a MiMo API key.
- **No secrets committed.** `.env` is gitignored. Only `.env.example` with empty values is in the repo.
- **No destructive autonomous actions.** The pipeline reads sample inputs and writes a markdown report. It does not call external systems, mutate databases, send messages, or trigger workflows.
- **Human review required.** Every report is assistant-grade output; a human is expected to review before acting.
- **Output is research support, not professional advice.** TicketTriage AI does not provide legal, financial, medical, or other professional advice.
- **Mock data only in the demo.** All inputs in `data/` are synthetic.
