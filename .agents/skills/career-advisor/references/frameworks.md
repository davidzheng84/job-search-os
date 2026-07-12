# Career Decision Frameworks

Codified frameworks used by `career-advisor`. Apply the one the command specifies. All person-specific values (weights, gates, comp floor) come from `profile.md`.

---

## 1. 80,000 Hours Career Triangle
Source: [80000hours.org/career-planning/](https://80000hours.org/career-planning/)

A career spans ~80,000 hours. Three factors matter for any role:

- **Impact — how much does this role matter *to your goals*?** Not "save the world" unless that's your aim. Sub-dimensions: does the company solve a real, durable problem? Is the industry growing over a 10-year horizon? Is there tangible output you can point to in 3 years?
- **Fit — does this match your skills, personality, and energy?** Anchor to `profile.md` §5 (what energizes/drains you, autonomy/novelty needs). Flag any role that would demand more sustained self-management than your current one (see `fit-and-energy.md` § Energy & Sustainability).
- **Career Capital — what will this give you next?** Three-question test: if you left in 3 years, would you be (1) *more employable*, (2) better-*networked* in a durable industry, (3) holding *authority/credential assets* that compound? If all three are "no," the job may pay but it's a career-capital dead end.

**Scoring:** each dimension 0–10; weighted sum per `scoring-rubrics.md`.

---

## 2. Ikigai (diagnostic, not prescriptive)
Four circles: **Love** (passionate about) · **Good at** (skilled at) · **World needs** (real demand) · **Paid for** (pays well). Intersections: Love+Good = Passion · Good+Paid = Profession · Needs+Paid = Vocation · Love+Needs = Mission.

**How to use:** diagnostic. If a role feels off, map it to which circle is missing. Keep your own working Ikigai in `profile.md` §4–5 and update it when it shifts.

*Illustrative (Steve):* Love = varied deal-making + solving technical-commercial problems; Good at = industrial automation + B2B sales + translating engineering to buyers; World needs = industrial decarbonization, data-center buildout, grid modernization; Paid for = high-stakes technical B2B sales/BD.

---

## 3. Designing Your Life — Odyssey Plans
Source: Burnett & Evans, Stanford Life Design Lab.

Three fully-developed 5-year futures:
- **Odyssey 1 — The Expected Path:** continue the current trajectory.
- **Odyssey 2 — The Alternative Path:** what if the expected path vanished tomorrow? A structural pivot.
- **Odyssey 3 — The Wild Card:** money and social expectations aside, what would you do?

For each: a year-by-year timeline · a ≤6-word evocative title · 3 questions it raises you can't yet answer · dashboard scores (1–5) for Resources required / Likability / Confidence / Coherence with your values.

**Purpose:** a forcing function against tunnel vision. Even when the Expected Path is right, having the alternatives mapped means the decision is *chosen*, not defaulted to.

*Illustrative (Steve):* Expected = senior AE → regional sales manager; Alternative = utility or cleantech BD pivot; Wild Card = own industrial-BD advisory practice.

---

## 4. Weighted Decision Matrix
For comparing multiple options (primarily offers). Columns = options, rows = criteria, each cell = raw 0–10, weight × raw = weighted, sum per option, highest = best.

Use the **standard criteria + weights from `scoring-rubrics.md`** (Comp, Stability, AI-proof, Parallel-venture synergy + opportunity cost, Career capital, Fit, Novelty Half-Life, Energy Fit, Commute). Adjust weights per your `profile.md`. Total = 100%; personality-related criteria (Fit + Novelty + Energy) sum to 20% by default because personality misfit ends jobs more reliably than comp or stability.

**Gates (auto-disqualify regardless of total):** outside your location limit · below your comp floor · >75% AI exposure without mitigation · a role in your exclusion categories. **Soft gates (memo must justify):** AI exposure >75% · Energy Fit raw demand ≥7. See `scoring-rubrics.md`.

---

## 5. WOOP (Wish / Outcome / Obstacle / Plan)
Source: Gabriele Oettingen. Turns a decision into executable action.
- **Wish:** the specific goal (e.g., "land a $160K commercial-development role within 12 months").
- **Outcome:** the best realistic result if it happens.
- **Obstacle:** the realistic *internal* barrier (e.g., "no direct utility experience → filtered on keyword pass").
- **Plan:** an if-then (e.g., "IF I see a mid-senior BD posting at a target company THEN I tailor with the relevant angle and reach out to one person internally within 72 hours").

Use after `screen`/`compare` produces a recommendation. Not a standalone command.

---

## 6. BATNA (Best Alternative To a Negotiated Agreement)
Source: Fisher & Ury, *Getting to Yes*. Before negotiating an offer, define:
- **BATNA:** what happens if this offer falls through? (Current role? Other pipeline?)
- **Walkaway:** the minimum terms below which BATNA beats accepting.
- **Target:** terms that make this clearly better than BATNA.
- **Anchor:** the first number on the table (typically 10–15% above target).

Used in the `negotiate` command.

---

## Framework selection cheat-sheet
| Situation | Framework(s) |
|---|---|
| One job to evaluate | 80K Hours + AI exposure + (optional) parallel-venture synergy |
| Multiple offers | Decision Matrix (+ BATNA for negotiation) |
| Career drift check | Ikigai (diagnostic) + energy audit |
| Long-term direction | Odyssey Plans |
| Role feels off | Ikigai (which circle is missing?) |
| Pre-negotiation | BATNA + total comp |
| Converting decision → action | WOOP |
