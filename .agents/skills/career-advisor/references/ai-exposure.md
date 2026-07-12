# AI Exposure (method + reference bands)

How to score a role's AI-exposure — the highest-weighted single criterion in the rubric (tune the weight in `profile.md` §6). This file is a **method**, not a fixed dataset: it tells you how to estimate exposure for *your* target roles and pull current numbers yourself.

## Where the numbers come from

Use the **Anthropic Economic Index** as your primary data source: [anthropic.com/economic-index](https://www.anthropic.com/economic-index) and its labor-market research. It maps what people actually ask AI to do onto the O*NET occupational task taxonomy:
- **Observed exposure** = % of an occupation's tasks where AI use is already happening.
- **Theoretical exposure** = % AI could theoretically do.

Cross-check with current labor-market signals (BLS, Goldman/WEF/large-bank reports) for the hiring-direction context. Re-pull quarterly (the `refresh` command automates this) — the numbers move.

## Exposure bands (score 0–10)

Find (or estimate) the role's observed exposure, then:

| Exposure | Band | Score | Gate |
|---|---|---|---|
| <15% | Green | 9–10 | — (10 only if also AI-Native Bonus) |
| 15–35% | Green | 7–8 | — |
| 35–45% | Green/Yellow | 6 | — |
| 45–60% | Yellow | 4–5 | flag in memo |
| 60–75% | Red | 1–3 | memo flag "high exposure" |
| >75% | Red | 0–2 | **HARD GATE — requires justification** |

**>75% hard gate:** not an auto-reject, but the memo MUST answer *why isn't this an auto-reject, and what's the mitigation?* Record a concrete commitment (e.g., "stepping stone to X in 18 months," or "I'll become top-decile AI-native so my output is 3x peers").

## Insulation factors (what makes a role AI-resistant)

Lower a role's exposure estimate if several apply; raise it if none do:
1. **Physical presence required** (site work, field inspection, commissioning).
2. **Regulated / credentialed work** (professional sign-off, safety-critical, compliance).
3. **High-trust B2B relationship selling** (multi-stakeholder, multi-month cycles, reference-driven).
4. **Cross-cultural / cross-context trust bridging** (judgment calls a model can't own).
5. **Physical-infrastructure adjacency** (utilities, plants, data centers, transport).
6. **Novel / first-of-kind work** (models are trained on the past; novel = less coverage).
7. **Sensitive negotiation** (M&A, major contracts, labor relations).

## Generic role-type reference (illustrative — verify current numbers)

| Role family | Rough observed exposure | Why |
|---|---|---|
| Technical / relationship B2B sales, senior BD | Low (~20–35%) | high-trust, multi-stakeholder, site-based |
| Senior engineering with physical/regulated scope | Low (~15–30%) | commissioning, sign-off, safety-critical |
| Industrial / infrastructure project management | Low-moderate (~25–40%) | physical execution, multi-vendor coordination |
| Solutions/sales engineering (software-heavy) | Moderate (~40–50%) | demo/proposal/Q&A AI-assisted → *become AI-native to do 2x* |
| Business/ops analyst, reporting | High (~50–70%) | analysis and reporting automating fast |
| Inside sales / SDR, data entry, entry-level coding, marketing copy | Very high (60–80%+) | commoditizing; avoid as a destination |

Entry-level knowledge work is contracting hardest; **senior roles are being reshaped, not eliminated.**

## AI-Native Bonus tier (+1.0 to the score)

Roles where being AI-skilled *is* the edge — you'd be wielding AI, not defended against it. Add 1.0 (cap 10) when the role is one where AI fluency widens what one person can own:
- AI-augmented BD / solution architecture (use AI to prep accounts, draft proposals, model deals at scale).
- Selling the AI/automation product itself (digital/industrial-AI solutions sales).
- Fast-growing physical-plus-digital sectors (data-center / AI-infrastructure BD).
- Cross-context bridging roles where AI widens the top of funnel but human trust closes.

## The real risk (put this in the memo)

For a well-insulated senior candidate, the biggest AI-era risk is usually **not replacement — it's stagnation**: staying in a role where you fail to become AI-native and get lapped by peers who do (AI-fluent workers command a large pay premium in the same roles). So bias toward roles where you can *visibly leverage* AI, not just defend against it. Note this in the `ai-audit` and `screen` outputs.

## Personalize it

Set your AI-exposure weight and your own read on which of your target roles are resilient vs. at-risk in `profile.md` §6. The tool will pressure-test your read against the exposure bands above rather than take it at face value.
