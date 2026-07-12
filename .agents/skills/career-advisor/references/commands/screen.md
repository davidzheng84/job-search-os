# Command: `screen`

**Purpose:** Evaluate ONE job posting → go/no-go decision memo with a weighted score.

**Trigger phrases:** "should I apply", "evaluate this job", "worth applying to", "screen this role", "quick check on this posting"

---

## Inputs
Ask for: the posting (URL or pasted JD), the company (if not obvious), and any special context ("a friend referred me," "the recruiter who rejected me last time reached out"). If the user just pastes a URL, run — don't over-ask.

---

## Workflow

### Step 1: Read context
- Read `profile.md`.
- Read `references/frameworks.md`, `references/scoring-rubrics.md`, `references/ai-exposure.md`, `references/fit-and-energy.md`, `references/scam-detection.md`, and (if the user has a parallel goal in `profile.md` §7) `references/parallel-venture-synergy.md`.

### Step 2: Extract role details
Company, title, seniority, location (check against `profile.md` §2), comp (see Step 2.5), industry/tech, reporting line/team size, travel, schedule/remote policy, any red-flag contract terms mentioned.

### Step 2.5: Live compensation lookup (MANDATORY)
**Run before any comp scoring, every time — inference-only anchoring is not acceptable.** Pull live data from at least 3 sources: Glassdoor, PayScale, Indeed (postings often show a band), Levels.fyi (tech), RepVue (sales roles — commission/quota data), or a role-specific aggregator for your region.

**Record in the memo (under "Live Compensation Data"):** cited data points with source URLs · base range · total-comp range (incl. variable/bonus structure) · comparison to your `profile.md` comp floor · a recommended anchor if applicable.

**Anchoring rules:** anchor at the **upper-MID** of live data, not the upper edge (leaves negotiation room) · always express a **range**, never a single number (recruiters treat single numbers as caps) · always clarify **base vs. total** · don't max out base on variable-heavy roles (total-comp framing beats base maximization). If a publicly-stated grade budget exists, use its floor as the negotiable range's floor and push up via your differentiators. If live data is thin, document the gap and flag the estimate as "inferred — verify at recruiter call."

### Step 3: Check hard gates (in order — stop at first failure)
1. **Location** — within your `profile.md` limit? If no → **AUTO-REJECT** (short memo).
2. **Comp floor** — does stated/estimated **total** comp clear your hard floor? If no → **AUTO-REJECT**. (Roles between your hard floor and target floor aren't auto-rejected but get a comp-risk note.)
3. **Exclusion category** — in your `profile.md` §2 exclusions? If yes → **AUTO-REJECT**.
4. **Stale/filled** — already rejected/filled with no new info? If yes → **AUTO-REJECT** referencing the prior decision.

If all pass, proceed to Block G.

### Step 3.5: Block G — Posting Legitimacy & Scam Screen (MANDATORY)
Run the two-axis screen per `references/scam-detection.md` before any fit scoring or tailoring.
1. **Scam axis** — any G1 kill-switch (money toward you, ID/banking before a signed offer, hire-with-no-interview, off-platform-only contact) → **LIKELY SCAM**, hard stop: do NOT score, tailor, or send PII; memo recommendation = "Do not engage — likely scam." Otherwise count G2 soft signals.
2. **Ghost axis** — count ghost signals (>60d old, evergreen "talent community" language, repost churn, freeze/layoff contradiction, ATS-absent, no named manager/close date).
3. **Verification** — confirm the exact req exists on the employer's official careers site / known ATS. Aggregator/DM only → mark unverified, resolve first.
4. **Score & verdict** = min(scam, ghost) on 0.0–5.0: ≥4.0 LEGIT → proceed · 3.0–3.9 VERIFY FIRST → resolve before tailoring · <3.0 DO NOT ENGAGE → recommendation defaults to "Pass — legitimacy" or "Pass — ghost." A ghost verdict also caps the Step 5.5 Success Probability. Record the Block G block in the memo.

### Step 4: Score each criterion (0–10) using `scoring-rubrics.md`
In order, documenting reasoning: Total comp · Stability · AI-proof (look up exposure via `ai-exposure.md`; apply the gate) · Parallel-venture synergy (if applicable) · Opportunity cost (inverted) · Career capital · Fit (incl. Tier per `fit-and-energy.md`) · Novelty Half-Life · Energy & Sustainability Fit (if raw demand ≥7, soft gate — memo needs an Energy Fit Justification) · Commute.

### Step 5: Calculate the weighted score
```
Total = 0.15·Comp + 0.10·Stability + 0.25·AIProof + 0.10·ParallelSynergy
      + 0.10·OpportunityCost + 0.05·CareerCapital + 0.05·Fit
      + 0.10·NoveltyHalfLife + 0.05·EnergyFit + 0.05·Commute
```
(If no parallel goal, redistribute the ParallelSynergy weight per `scoring-rubrics.md`.) Result 0–10.

### Step 5.5: Success Probability Gate
Estimate **P(you receive an offer)** and gate at your mode threshold (active-hunt 15% / selective 25% / preservation 35%). Anchor by funnel state, apply lifters/blockers, and check the **Down-Level Penalty** (if the role's minimum quals sit materially below your profile → cap P at 10% → default "Pass — down-level" unless a Down-Level Justification is recorded). Below threshold → recommendation defaults to "Pass — probability gate" unless a Success Probability Override Justification (strategic reason + cost cap + learning value) is recorded. Full mechanics in `scoring-rubrics.md`.

### Step 6: Stress-test (before writing the memo)
Answer honestly, per `fit-and-energy.md` § Decision biases:
1. Is this exciting because of the *work*, or just the *novelty*?
2. Is a "the team seems nice" instinct inflating the fit score?
3. Am I discounting the opportunity cost on my parallel goal (if any)?
4. What does this role look like in year 2? Year 3? (Novelty Half-Life sanity check.)
5. Is there hidden energy demand the JD didn't admit to (open office as "collaborative," "always available" in benefits, "brand ambassador" without latitude)?
6. What tier does this role project to in 18 months (trajectory, not just title)?
7. What's the BEST reason NOT to apply?

### Step 7: Produce the memo
Use `templates/screen-memo.md`. Save to `data/decisions/screen_YYYY-MM-DD_<company-slug>_<role-slug>.md`.

### Step 8: Verbal summary (~100 words)
One-line recommendation (apply aggressively / apply / apply only if pipeline thin / skip / reject / pass — probability gate / do not engage — legitimacy) · score (X.X/10) · P(success) (X% + funnel state + top lifter/blocker) · top 3 drivers · biggest risk · link to memo. If a gate triggered, name it and state what would clear it.

### Step 9: If applying, hand off to `resume-forge`
Suggest: "Ready to tailor the resume? Invoke `resume-forge` with this posting." Do NOT auto-run — the user decides when to apply.

---

## Edge cases
- **No comp stated:** research comparables; caveat in the memo; bias conservative.
- **Inside info on a company** (e.g., a friend works there): use it; cite the source.
- **Adjacent to a prior rejection:** note the prior outcome; assess whether a different req/hiring-manager/product-line justifies reapplying.
- **In your watch list:** factor positively (pre-vetted) but don't skip the rubric.

## Anti-patterns (do NOT do)
- Don't score above 5 on any criterion without a concrete reason.
- Don't hand-wave AI exposure — look it up or estimate transparently.
- Don't let comp carry a score alone (comp 9 + everything-else 4 ≠ an 8).
- Don't recommend "apply aggressively" unless the total is 8.0+.
