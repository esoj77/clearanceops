#!/usr/bin/env python3
"""Generate a deterministic ClearanceOps sample brief from JSON signals."""

from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path
from typing import Any


def bullet_list(items: list[str]) -> str:
    return "\n".join(f"- {item}" for item in items)


def render_signal(index: int, signal: dict[str, Any]) -> str:
    labels = ", ".join(f"`{label}`" for label in signal.get("labels", []))
    sources = bullet_list(signal.get("sources", []))
    return f"""## Signal {index} — {signal['title']}

Labels: {labels}

Why it matters:
{signal['why_it_matters']}

Who cares:
{signal['who_cares']}

Recommended action:
{signal['recommended_action']}

Customer takeaway:
{signal['customer_takeaway']}

Sources to attach in a real brief:
{sources}
"""


def render_brief(signals: list[dict[str, Any]]) -> str:
    sections = [render_signal(i, signal) for i, signal in enumerate(signals, start=1)]
    return f"""# ClearanceOps Weekly Signal Brief — Demo Output

Generated: {date.today().isoformat()}
Audience: federal contractors, cyber compliance leads, RMF/ATO teams, and capture managers.

## Executive summary

ClearanceOps filters public federal cyber, compliance, and procurement signals for contractor impact. This demo brief shows the output format: concise signal, why it matters, who cares, recommended action, customer takeaway, and source trail.

{chr(10).join(sections)}
## Recommended next actions

- Review proposal boilerplate for unsupported compliance or AI-governance claims.
- Separate operational vulnerability response from contract/compliance/customer-reporting impact.
- Keep a reusable source trail for any claim that may appear in customer, proposal, or ATO material.

## Approval and safety notes

Prepared as a demo artifact. Human approval is required before customer delivery, public posting, invoicing, Stripe product creation, or making claims about a customer's compliance status.
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a ClearanceOps Markdown brief from JSON signals.")
    parser.add_argument("--input", required=True, help="Path to input JSON signal list")
    parser.add_argument("--output", required=True, help="Path to output Markdown brief")
    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)
    signals = json.loads(input_path.read_text(encoding="utf-8"))
    if not isinstance(signals, list) or not signals:
        raise ValueError("Input must be a non-empty JSON list of signals")

    brief = render_brief(signals)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(brief, encoding="utf-8")
    print(f"Wrote {output_path} ({len(signals)} signals)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
