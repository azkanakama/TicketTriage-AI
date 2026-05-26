# Token Consumption — TicketTriage AI

## Per-Agent Table

| Agent | Stage type | Token footprint |
|-------|-----------|-----------------|
| Ticket Loader Agent | extraction or judgment | small to large |
| Intent Classifier Agent | extraction or judgment | small to large |
| Severity Scorer Agent | extraction or judgment | small to large |
| Owner Router Agent | extraction or judgment | small to large |
| Deflection Finder Agent | extraction or judgment | small to large |
| SLA Risk Analyst Agent | extraction or judgment | small to large |
| Triage Brief Agent | extraction or judgment | small to large |

## Daily Usage

Estimated daily run volume: **36,000,000 tokens**.

## Monthly Usage

Steady-state monthly volume: **1,080,000,000 tokens**.

## Scale Usage

Support-Org scale projected monthly volume: **4,000,000,000+ tokens**.

## Why Max-Tier Helps

The long-context synthesis and judgment agents in this pipeline are MiMo V2.5 Pro candidates. A standard allocation is comfortable for the public demo, but support org-scale rollout pushes the long-context stages well beyond a non-Max tier in steady state.

## Why Standard Allocation May Be Insufficient

- Long, multi-source inputs at the Pro stages.
- Frequent reruns for QA and human-in-the-loop review.
- Burst patterns at month-end / incident windows.
