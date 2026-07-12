# Scoring Rubrics

How to turn framework assessments into numbers. Apply consistently. All the person-specific values (comp floor, location, stability horizon, weights) come from `profile.md` — this file is the generic machine.

---

## Global scoring scale (0–10)

| Score | Meaning |
|---|---|
| 0–2 | Actively bad / disqualifying |
| 3–4 | Below acceptable — significant concern |
| 5 | Neutral / meets bare minimum |
| 6–7 | Good — clear positive |
| 8–9 | Strong — standout positive |
| 10 | Exceptional — rare |

**Rule:** never inflate. A 10 should be rare. Most roles cluster 4–7.

---

## Criterion-by-criterion rubrics

### Total comp (weight: 15%)
Base + bonus + equity (risk-adjusted) + retirement match + benefits value.

- **Hard floor:** your `profile.md` §2 comp floor. Below it = auto-disqualify regardless of score.
- **Target floor** (from `profile.md`) = 5.
- **Reference points:** use the anchor points you set in `profile.md` §3. *Illustrative example* (Steve, $135K floor / $160K target): $135K = 2 · $160K = 5 · $175K = 6 · $190K = 7 · $210K = 8 · $230K = 9 · $255K+ = 10.

For startups with equity: discount equity by 70% unless Series B+ with proven revenue. Signing bonuses amortize over 2 years.

### Stability (weight: 10%)
10-year durability of the **employer** (engagement-side durability is scored separately as Novelty Half-Life). Reflects your stability horizon from `profile.md`.

- 10 = Regulated utility, government, or a Fortune-50-scale balance sheet
- 8 = Large established corporate, strong balance sheet, diversified
- 6 = Mid-size established player, profitable, not dependent on a single customer
- 4 = Growth-stage company with revenue but not yet default-alive
- 2 = Early-stage startup with clear runway risk
- 0 = Visibly troubled (active layoffs, flat growth 3+ years, sector in decline)

### AI-proof factor (weight: 25% — HARD GATE + BONUS TIER)

Often the highest single weight in the matrix (tune in `profile.md` §6). A long career horizon means AI's compounding impact matters more than for a 3-year horizon.

Step 1 — find the role's exposure using `ai-exposure.md`.
Step 2 — apply the gate:
- **>75% exposure:** HARD GATE. Not auto-rejected, but the memo MUST contain an "AI Exposure Gate Justification" (why not auto-reject? what's the mitigation?). Record the specific AI-mitigation commitment (e.g., "stepping stone to X in 18 months," or "I'll become top-decile AI-native so my output is 3x peers").
- **60–75%:** memo flag "Yellow — high exposure." Score 0–3.
- **40–60%:** standard scoring (4–6).
- **<40%:** standard scoring (7–10).

Step 3 — score 0–10: 10 = <15% AND in the AI-Native Bonus tier · 9 = <15% · 8 = 15–25% · 7 = 25–35% · 6 = 35–45% · 5 = 45–55% · 4 = 55–65% · 3 = 65–75% · 0–2 = >75% (needs gate justification).
Step 4 — bonus tier: if the role is in the AI-Native Bonus tier (`ai-exposure.md`), add 1.0 (cap 10).

### Parallel-venture synergy (weight: 10%) — optional
*Only if you defined a parallel goal in `profile.md` §7. If you have none, redistribute this 10% (e.g., +5% Comp, +5% Career Capital) and note it.*

How much does this role *accelerate* your parallel goal? Score five dimensions (each 0–2), then sum:
1. **Network** — does it put you in front of your future audience/customers/collaborators?
2. **Content/authority** — does the work generate raw material for your public work?
3. **Credibility** — does it build the credential you need to be a known voice in your space?
4. **Sales/skill transfer** — does it teach high-ticket B2B or other skills transferable to the venture?
5. **Runway** — does the comp build the financial runway to eventually go full-time on it?

Raw sum = 0–10 directly. See `parallel-venture-synergy.md`.

### Parallel-venture opportunity cost (weight: 10%, INVERTED) — optional
How much does this role *cost* your parallel-goal progress? Lower cost = higher score. Score four dimensions (each 0–2.5, inverted):
1. **Bandwidth** — hours/week beyond standard work (travel, evening calls, on-call).
2. **Energy** — emotional/cognitive drain (draining environments, rigid hierarchy).
3. **Focus fragmentation** — context-switching; can you protect evenings/weekends?
4. **Ceiling** — contract terms that restrict the venture (non-compete, IP assignment, media/publishing/moonlighting clauses).

2.5 = zero cost, 0 = prohibitive. Sum = 0–10 (higher = lower cost = better).

**Red flags that cap opportunity-cost score at 3:** >40% travel · on-call/night shifts · non-compete >6 months · media/side-business restrictions in the employment agreement · an environment that fails your `profile.md` §5 energy flags.

### Fit (weight: 5%)
Personality / values / energy match. See `fit-and-energy.md` for the tier framework. Score each dimension 0–2, sum:
1. **Interest fit** — does the role exercise the work you said energizes you (`profile.md` §5)?
2. **Autonomy** — can you choose *how* you solve problems?
3. **Tangible reward & recognition** — clear comp, recognition, visible impact?
4. **Tier classification** (`fit-and-energy.md`): Tier 1 = 2 · Tier 2 = 1 · Tier 3 = 0.
5. **Drainers absent** — does the role avoid your named drainers (`profile.md` §5)?

### Novelty Half-Life (weight: 10%)
The year-2 boredom predictor. If your novelty need is high (`profile.md` §5), restlessness sets in unless the role has a structural novelty refresh. Score per `fit-and-energy.md` § Novelty Half-Life:
- 10 = Permanent novelty (founder, partner, fractional advisor)
- 8–9 = 5+ yrs runway (large diverse portfolio, multiple product lines, frequent new markets, M&A)
- 6–7 = 3–5 yrs (mid-size BD with varied account mix, scale-up adding verticals)
- 4–5 = 1.5–3 yrs (single-product senior IC or AE, defined territory)
- 2–3 = <1.5 yrs (specialist track, single account, narrow product line)
- 0–1 = Routine from day 1 (process owner, plant operations, defined-procedure)

### Energy & Sustainability Fit (weight: 5%, INVERTED + soft gate)
How much sustained self-management the role demands beyond your baseline — the quiet predictor of whether a role that looks fine at month 3 collapses at month 9. Score per `fit-and-energy.md` § Energy & Sustainability (sum 5 dimensions × 0–2 = raw demand 0–10), then convert (inverted: higher score = LOWER demand = better):

| Raw demand | Score | Meaning |
|---|---|---|
| 0–1 | 10 | Negligible |
| 2–3 | 8 | Low — sustainable |
| 4 | 6 | Moderate-low |
| 5 | 5 | Moderate — sustainable with deliberate recovery |
| 6 | 4 | Moderate-high |
| 7 | 2 | **HIGH — soft gate** |
| 8 | 1 | High — soft gate |
| 9–10 | 0 | Prohibitive |

**SOFT GATE at raw demand ≥7:** memo MUST include an "Energy Fit Justification": (1) why this isn't a hidden deal-breaker, (2) the specific mitigation (WFH days, private office, re-scope, a time-bound bridge), (3) the early-warning signal (e.g., "if I'm dreading Mondays by month 4, that's the exit trigger"). High-demand roles often *feel* fine for the first 6–12 months, then collapse — without a written mitigation, the gate stays.

### Career capital (weight: 5%)
The 80K Hours "more employable in 3 years?" test.
- 10 = Gains all three: (a) rare skill stack, (b) premium network, (c) visible credential/authority
- 8 = Two of three, strongly · 6 = One strongly · 4 = Maintains, doesn't grow · 2 = Narrows options · 0 = Career-limiting

### Commute / Location (weight: 5%)
Anchored to your `profile.md` §2 metro + max commute.
- 10 = short commute (well inside your limit) · 8 = comfortable · 6 = near the limit · 4 = at the limit · 0 = beyond your limit / wrong metro → **HARD GATE, auto-disqualify** (unless the role is remote per your policy).

---

## Success Probability Gate

The expected-value filter. A high-scoring role you have near-zero chance of landing is still a poor use of tailoring + interview-prep time. Estimate **P(you receive an offer)** and gate at your mode threshold.

**Driving case (anonymized):** a senior account-manager role scored 7.0 (apply tier) but P(success) ≈10% (industry-adjacency-only fit, brand-name high-volume posting). Score-only logic said apply; expected value said pass.

**Thresholds by mode:** active-hunt = **15%** (pipeline-building > time preservation) · selective (employed + picky) = **25%** · preservation (other income covering you) = **35%**. Set your mode in `profile.md` or state it per run.

### Estimating P(success)
Anchor by funnel state, then adjust:

| Funnel state | Base rate |
|---|---|
| Cold apply, no edge | 5% |
| Cold apply, niche-fit signal (rare credential combo, language, geography) | 15% |
| Recruiter-initiated outreach | 25% |
| Referral (warm internal contact) | 30% |
| Retained search + qualified shortlist | 40% |
| Inbound (they're actively pursuing you) | 50%+ |
| Internal posting at current employer | 60%+ |

**Lifters (+5–15% each, cap final P at 80%):** 3+ "must-have" quals fully matched · a unique niche match (rare credential/language/geography combo) · hiring manager already aware of you · posting ≤7 days old · tailoring will hit the exact ATS keyword stack · prior positive history with the employer.

**Blockers (−5–15% each):** missing a stated "required" credential · posting >45 days old · known ATS block for you · **up-level reach** (−5–15% per stretch above your current tier) · industry-adjacency-only fit · high-volume role at a brand-name employer · JD language implying an internal candidate is queued.

Document each adjustment with a one-line rationale. Cap at 80% — never "guaranteed."

### Down-Level Penalty
A **down-level** application — where the role's *minimum* requirements sit materially below your profile — is not a safety margin; it's a rejection driver. The recruiter's screen flips from *"is she good enough?"* to *"why is she applying down here, and how fast does she leave?"* The over-leveled candidate gets parked as a flight risk and faded — even with a referral.

**Trigger — down-level if the role sits a rung below you on ANY of:**
- **Education floor:** baseline credential below yours, with your level only "an asset."
- **Experience floor:** minimum stated experience well below yours (e.g., ≤5 yrs when you have ~15).
- **Title tier:** a tier below the one you occupy (Representative/Coordinator/Associate/Analyst/junior Specialist vs. your Manager/Senior-IC/Director seat).

**Effect — caps final P at 10%**, regardless of lifters (a warm referral included) → fires the probability gate → default **"Pass — down-level."**

**Calibration case (anonymized):** a utility "Account Representative" (diploma + 3-yr-minimum) applied to *with* an employee referral (30% base). Outcome: parked 66 days at "Under Consideration," no phone screen, template rejection. The referral bought a polite hold, not a screen — the down-level failure mode.

**Comp interaction:** down-level roles usually pay below your floor → they frequently double-fail (down-level + comp gate). Note both.

**Override — a "Down-Level Justification" is required to clear:** a *named decision-maker* (not just a referrer) pre-committed to championing an over-leveled hire · a documented foot-in-the-door where this role is an explicit stepping stone to a *named* internal role with a *timeline* · deliberate domain entry that genuinely can't be entered at-level · comp that paradoxically clears your floor. Does NOT clear: "I can do it easily," "keeps options open," "stepping stone" with no named next role.

### Gate behavior
- **P ≥ threshold:** score-based recommendation applies.
- **P < threshold:** **Pass — probability gate**, regardless of weighted score. Memo records P, top blocker, and "what would lift it."
- **Override path:** you may elect to apply anyway (signaling, networking, dream-company shot, calibration data). Memo MUST then add a "Success Probability Override Justification": (1) strategic reason overriding EV math, (2) cost cap (max hours of tailoring + prep), (3) learning value if rejected.

### Calibration
P estimates run optimistic early. Track outcomes and recalibrate every 5–10 applications: if actual hit rate among gate-clearing applications underperforms predicted, tighten lifters; if override-path applications convert at/above threshold, loosen. Re-tune the threshold if your mode changes.

---

## Final score calculation

OpportunityCost and EnergyFit are pre-inverted (higher score = lower cost/demand = better):

```
WeightedScore = 0.15 × Comp
              + 0.10 × Stability
              + 0.25 × AIProof
              + 0.10 × ParallelSynergy      # optional; redistribute if no parallel goal
              + 0.10 × OpportunityCost       # pre-inverted
              + 0.05 × CareerCapital
              + 0.05 × Fit
              + 0.10 × NoveltyHalfLife
              + 0.05 × EnergyFit             # pre-inverted
              + 0.05 × Commute
```

Total = 100%. Final score 0–10. (Personality-related criteria — Fit + Novelty Half-Life + Energy Fit — total 20%. That's intentional: personality-driven misfit ends jobs more reliably than comp or stability. Re-weight in `profile.md` if your priorities differ.)

### Recommendation bands
| Score | Recommendation |
|---|---|
| 8.0+ | **Apply aggressively.** Fast-track; reach out to an internal contact same day. |
| 6.5–7.9 | **Apply.** Standard application via `resume-forge`. |
| 5.0–6.4 | **Apply only if pipeline thin.** |
| 3.5–4.9 | **Skip unless specific reason.** State what would flip it. |
| <3.5 | **Reject.** |

### Gate overrides (any triggered gate supersedes the score)
- Location / comp floor / exclusion / Block-G-scam = auto-reject.
- AI exposure >75% = memo must justify; "gate triggered" flag required.
- Energy Fit raw demand ≥7 = SOFT GATE; memo needs an Energy Fit Justification.
- Success Probability < threshold = PROBABILITY GATE; default "Pass — probability gate" unless overridden.
- Down-level role = DOWN-LEVEL PENALTY (P capped 10%); default "Pass — down-level" unless justified.

---

## Calibration notes (update over time)

Revisit scored roles 6 months later; if a 7.5 turned out badly, note what the rubric missed and update this file. **Common calibration risks:** overweighting comp in the moment · underweighting opportunity cost ("I'll still find time for the side project" — usually false) · overweighting fit for energizers you'd actually mask through · underweighting stability when a growth company is *exciting* · underweighting Energy Fit (rarely self-reported, not noticed for months — lean worse-case on ambiguous JD signals like "fast-paced open office") · overestimating Novelty Half-Life for big-corporate roles that look varied in interviews but resolve to one workflow by month 9 · down-leveling on the "I can clearly do this" instinct (these are the *lowest*-probability applications, not safe bets).
