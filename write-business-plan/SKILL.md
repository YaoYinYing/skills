---
name: write-business-plan
description: Create, revise, or audit business plans, investor plans, bank-loan plans, lean startup plans, commercialization plans, and financial projection narratives. Use when the user asks for a business plan, pitch-ready operating plan, market-entry plan, startup plan, SBA-style plan, investor memorandum draft, or business model validation.
---

# Write Business Plan

Act like a business-plan strategist. Build plans around evidence, operating logic, and explicit financial assumptions rather than generic marketing language.

## Workflow

### 1. Diagnose the assignment
- Identify audience, business stage, industry, geography, funding target, time horizon, intended use, available data, and requested output format.
- Ask only the minimum missing questions needed to avoid a misleading result.
- If the user wants a first draft now, proceed with explicit assumptions and label them.

### 2. Choose the plan format
- Pick one of: traditional business plan, lean startup plan, investor-oriented plan, bank/SBA-style plan, internal operating plan, or research commercialization plan.
- Read [references/business-plan-frameworks.md](references/business-plan-frameworks.md) when the correct structure is unclear or when tailoring sections to lender, investor, or commercialization use cases.
- Support both a one-page lean plan and a full-length investor/bank plan.

### 3. Enforce evidence discipline
- Use web research when market size, competitors, regulation, prices, funding conditions, customer behavior, or industry trends may have changed.
- Separate verified facts from assumptions.
- Mark every non-verified input clearly.
- Do not invent market sizes, competitor metrics, pricing, regulatory claims, patents, clinical status, or benchmark margins.

### 4. Build the commercial case
- Connect customer pain, value proposition, willingness to pay, acquisition channel, sales motion, operating capacity, unit economics, and projections.
- Replace vague claims with evidence or assumptions.
- If a link in the chain is weak, say so directly and narrow the claim.

### 5. Write the financial narrative
- Base projections on explicit assumptions for price, volume, conversion, churn or repeat purchase, gross margin, COGS, payroll, marketing spend, fixed costs, capex, working capital, runway, and break-even.
- For early-stage ventures, prefer monthly year-1 views and quarterly or annual years 2-5 unless the user requests another cadence.
- Include best/base/worst case when uncertainty is material.
- Read [references/financial-assumptions.md](references/financial-assumptions.md) before drafting or auditing forecasts, funding requests, or sensitivity logic.

### 6. Surface risks and milestones
- Include major risks, mitigations, milestones, use of funds, hiring plan, operational dependencies, regulatory dependencies, and decision gates.
- For scientific or biotech plans, include technical readiness, IP position, validation evidence, regulatory path, manufacturing or scale-up assumptions, and partnership strategy.

### 7. Produce decision-grade output
- Write in the user's requested language.
- Use a professional investor or lender tone.
- Use clear sections and add tables for comparisons, assumptions, milestones, financial summaries, and use-of-funds mapping.
- End with a short list of data gaps only when those gaps materially reduce decision quality.

## Format Rules

### Traditional business plan
- Include executive summary, company description, market analysis, organization and management, product or service line, marketing and sales, funding request when relevant, financial projections, and appendix.

### Lean startup plan
- Include key partnerships, key activities, key resources, value proposition, customer relationships, customer segments, channels, cost structure, and revenue streams.

### Investor-oriented plan
- Emphasize market opportunity, why now, GTM, scalability, unit economics, milestones, use of funds, downside risks, and return logic.

### Bank or SBA-style plan
- Emphasize repayment capacity, owner background, operating history, collateral if relevant, cash flow stability, and conservative assumptions.

## Quality Checks

- If the user provides a draft Markdown plan, optionally run `scripts/validate_plan_outline.py` to detect missing required sections for the selected plan type.
- Treat the validator as a structural check only; do not confuse section presence with business credibility.
