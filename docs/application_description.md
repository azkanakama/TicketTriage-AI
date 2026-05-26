# Application Description — TicketTriage AI

## Project Summary

TicketTriage AI is a MiMo-powered terminal-first multi-agent support ticket triage system that converts noisy customer tickets into intent labels, severity, owner routing, deflection candidates, and SLA risk briefs.

## Problem

Support teams burn cycles re-reading the same kinds of tickets, mis-routing severity, and missing SLA risk. TicketTriage AI turns raw ticket text into structured intent, severity, ownership, and deflection signals that a human can review before acting.

## Solution

A terminal-first multi-agent pipeline. The system ingests support tickets signals, routes them through specialized agents, tracks token usage per stage, and emits structured reports. The pipeline is deterministic in mock mode, which makes the demo reproducible without any external dependency.

## Multi-Agent Workflow

- Ticket Loader Agent: Loads and normalizes raw support ticket records and metadata.
- Intent Classifier Agent: Classifies the user's intent into a small fixed taxonomy.
- Severity Scorer Agent: Scores ticket severity with reason codes.
- Owner Router Agent: Routes the ticket to the right team or queue.
- Deflection Finder Agent: Surfaces docs or self-serve answers that could deflect the ticket.
- SLA Risk Analyst Agent: Estimates SLA breach risk and recommends escalation.
- Triage Brief Agent: Composes a per-ticket triage brief for the on-call agent.

## MiMo Relevance

The pipeline is designed for the MiMo V2.5 / V2.5 Pro pair:

- **MiMo V2.5** — high-throughput extraction and structural classification stages.
- **MiMo V2.5 Pro** — long-context synthesis, judgment, and final summary stages.

A Token Usage Tracker provides per-agent cost visibility, which is necessary for production-scale operation.

## Expected Usage

- Daily: 36,000,000 tokens.
- Monthly: 1,080,000,000 tokens.
- Support-Org scale: 4,000,000,000+ tokens per month.

## Proof Materials

Five recommended captures:

1. GitHub repo root.
2. Terminal `python3 main.py` output.
3. Token usage table.
4. A generated sample report.
5. `secret_scan.sh` passing.
