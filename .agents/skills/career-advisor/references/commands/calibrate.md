# Command: `calibrate`

Audit past recommendations against outcomes and detect systematic bias.

## Workflow

1. Read `profile.md`, `../scoring-rubrics.md`, past decision memos, and the user's outcome notes.
2. Select decisions old enough to evaluate. Separate prediction quality from luck and from execution quality.
3. For each decision, compare predicted score/risk with what happened: interviews, offers, role quality, energy, compensation, stability, and regret.
4. Identify recurring errors such as optimism, down-level tolerance, compensation anchoring, novelty overvaluation, employer-brand halo, or excessive risk aversion.
5. Propose weight or threshold changes with before/after examples.
6. Ask for approval before changing `profile.md` or a rubric.
7. Save a concise calibration memo to `data/decisions/calibrate_YYYY-MM-DD.md`.

Do not retrofit the original rationale. Quote or link the contemporaneous memo so hindsight remains visible.
