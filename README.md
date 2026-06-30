# ClearanceOps

ClearanceOps is a Hermes-run cyber/GovCon intelligence business for federal contractors.

This repository is a minimal demo artifact for the Hermes Agent Accelerated Business Hackathon. It shows the operating workflow, source-filtering rubric, sample customer deliverables, and a tiny deterministic script that turns source signals into a customer-ready Markdown brief.

## What it does

ClearanceOps uses Hermes to:

1. Monitor public federal cyber, compliance, and procurement sources.
2. Filter for contractor-impacting signals.
3. Produce concise customer-ready intelligence briefs.
4. Draft Stripe/customer/subscription operations.
5. Maintain approval gates before external actions.

## Why it matters

Federal contractors are flooded with public cyber and compliance updates. ClearanceOps turns that noise into actionable business intelligence: what changed, why it matters, who cares, what to do, and which sources support the recommendation.

## Target customers

- Small GovCon firms
- Cyber compliance teams
- ISSOs/ISSMs
- RMF/ATO teams
- Capture/proposal teams
- Consultants supporting federal programs

## Example products

- Weekly Signal Brief: $49/month
- Team Brief: $299/month
- Custom Research Packet: $500–$1,500 one-off

## Hermes workflow

```text
Source intake
  -> relevance filtering
  -> contractor-impact analysis
  -> source-backed brief generation
  -> customer/product packaging
  -> Stripe/customer operations draft
  -> human approval gate
  -> delivery/posting/invoicing only after approval
```

## Run the demo generator

```bash
python3 scripts/generate_sample_brief.py   --input data/sample_signals.json   --output outputs/weekly-signal-brief.md
```

The generated output is a Markdown brief suitable for the demo recording.

## Repository map

```text
clearanceops/
  README.md
  data/sample_signals.json
  prompts/source-filter-rubric.md
  prompts/brief-generator.md
  prompts/customer-ops.md
  samples/weekly-signal-brief-sample.md
  samples/stripe-product-draft.md
  scripts/generate_sample_brief.py
```

## Safety model

ClearanceOps is designed for regulated and security-sensitive professional services. Hermes may draft recommendations, customer communications, subscription copy, and operational steps, but human approval is required before:

- sending emails
- posting publicly
- spending money
- invoicing customers
- changing customer-facing systems
- making claims about compliance status

## Hackathon

Built for the Hermes Agent Accelerated Business Hackathon presented by NVIDIA AI × Stripe × Nous Research.
