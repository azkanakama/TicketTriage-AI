# Proof Materials — TicketTriage AI

## Recommended Screenshots

1. **GitHub repo root** — show repo URL and tree.
2. **Terminal `python3 main.py`** — show banner, per-agent output, final summary.
3. **Token usage / `docs/token_consumption.md`** — show ledger and per-agent footprint.
4. **A generated sample report** — show one of the markdown reports under `reports/`.
5. **`bash scripts/secret_scan.sh`** — show passing scan.

## Terminal Run Proof

`python3 main.py` should produce a single screen of clean output suitable for a screenshot. No truncated JSON, no massive logs.

## Report Proof

Each project ships 5 sample reports under `reports/`. A generated report is also written to `reports/generated_*.md` at runtime (gitignored).

## Token Usage Proof

`token_tracker.TokenLedger.render_table()` prints a fixed-width table that screenshots cleanly.

## Secret Scan Proof

`scripts/secret_scan.sh` prints `Secret scan passed: no real credentials found.` on a clean repo and exits 0.

## GitHub Repo Proof

Public repo at `https://github.com/azkanakama/TicketTriage-AI`.
