---
name: quarterly-career-refresh
description: Run a scheduled quarterly career-health and market-intelligence review using profile.md, prior decisions, labor-market evidence, and AI-exposure changes. Use for recurring drift detection and evidence refresh, not continuous job hunting or automatic applications.
---

# Quarterly Career Refresh

Check whether the assumptions behind the user's career plan still hold.

## Inputs

- `profile.md`
- Latest `data/decisions/north-star_*.md`, `refresh_*.md`, and `ai-audit_*.md`
- `routines/quarterly-refresh/refresh-state.json` copied from the template
- Current user-provided employment and constraint changes

## Workflow

1. Read the inputs and confirm the review period.
2. Research material changes in the user's occupation, industry, geography, compensation, employer health, and AI adoption. Prefer official statistics, company filings, regulator data, and clearly dated primary research.
3. Compare new evidence with the prior baseline. Report deltas and confidence, not a general news summary.
4. Reassess task-level AI exposure only where new adoption or capability evidence changes the estimate.
5. Check the user's current role for structural changes: scope, autonomy, stability, learning, compensation, workload, and sustainable fit.
6. Identify at most three decisions or assumptions that deserve a fresh `north-star`, `focus`, or `ai-audit` run.
7. Write `data/decisions/quarterly-refresh_YYYY-Q#.md` using the career-advisor market-intelligence structure.
8. Update local state only after a successful report.

## Quiet-by-default behavior

No material change is a valid result. Do not manufacture urgency, surface random jobs, or encourage a move solely because a quarter passed. Never contact employers or modify external systems.
