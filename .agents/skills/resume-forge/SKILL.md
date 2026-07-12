---
name: resume-forge
description: "ATS-optimized tailored resumes and cover letters from a verified experience bank. Every claim traces to experience-bank.md — zero fabrication. Trigger on: 'tailor my resume for [company/role]', 'apply to [company/role]', 'here's a job description', 'update my resume with [new experience]', 'refresh resume best practices'."
---

# resume-forge
> Tailored, ATS-optimized resumes and cover letters, built from a verified experience bank.
> **Every claim in every output traces to `experience-bank.md`. Zero fabrication.**

The point of this skill is not to write resumes *faster* — it's to write them *honestly and well*: real claims, right authority level, keywords where the ATS looks, framed at the right seniority tier. It reads your `profile.md` for gates and your `experience-bank.md` for facts.

## Trigger phrases
- "Tailor my resume for [company/role/JD]" · "Apply to [company/role]" · "Here's a job description — [text/URL]"
- "Update my resume with [new experience/achievement/cert]" · "I just [closed a deal / got promoted / finished a course]"
- "Refresh resume best practices"

## Files
```
resume-forge/
  SKILL.md              ← this file
  experience-bank.md    ← MASTER: every verified career fact (you create it from experience-bank.template.md)
  best-practices.md     ← ATS/format rules (refresh quarterly)
  changelog.md          ← log every experience-bank change here
  bases/                ← base resume skeletons: sales-bd / engineering / hybrid
  scripts/              ← generate_resume.py, generate_coverletter.py (markdown → .docx/.pdf, lint inline)
```

## Claim-strength tagging
Sensitive bullets in `experience-bank.md` carry a `[claim: lead | contributor | participant]` tag = the maximum verb authority allowed:
- `[claim: lead]` → "Led / Directed / Owned / Drove" OK
- `[claim: contributor]` → "Contributed to / Collaborated on / Supported" — do NOT upgrade to "led" without confirmation
- `[claim: participant]` → "Participated in / Assisted with" — do NOT upgrade without confirmation

Check tags before assigning verbs (Steps 6 and 8). Untagged bullet → default to the most conservative verb and flag it.

**Workspace paths:** read `profile.md` from the current project/workspace root; write applications to `data/applications/`. If `profile.md` is missing, stop and ask the user to copy and complete `profile.template.md`.

---

## WORKFLOW 1: TAILOR FOR A JOB

### Step 1 — Parse the JD
Extract: title, company, location, seniority, required vs. preferred quals, key responsibilities, industry, comp (if stated), credential requirements. Build a **weighted keyword table** (15–25 exact JD terms, ranked 1–10 by prominence: 10 = in the title/first responsibilities; 8–9 = required, repeated/"must have"; 6–7 = required once; 4–5 = preferred; 1–3 = implied/context). Save under **JD Keyword Ranking** in `notes.md` — drives Step 6 placement and Step 7.6 scoring.

### Step 2 — Fit gate (reads `profile.md`)
- **Location:** within your `profile.md` §2 limit? If it requires relocation / remote-in-another-city → **STOP, report, don't proceed.**
- **Comp:** if a band is stated and total is clearly below your `profile.md` floor → **STOP, report, ask whether to override.** Treat ambiguous bands as "verify in Step 2.6."
- **Role type:** clearly outside your target families → flag, don't auto-refuse.

### Step 2.6 — Live compensation lookup (MANDATORY)
Before any comp language, anchor, or recruiter-call coaching. Inference-only anchoring is not acceptable. Pull ≥3 live sources (Glassdoor, PayScale, Indeed, a role-specific aggregator, RepVue for sales, Levels.fyi for tech). Record in `notes.md` → base range + total range (with variable structure) + sample sizes + source URLs + comparison to your floor + a ready-to-paste anchor. **Anchoring rules:** upper-MID not upper-edge · always a range, never a single number (recruiters treat singles as caps) · always base vs. total · don't max base on variable-heavy roles · never quote a salary in the cover letter unless required (the application comp field is the right channel).

### Step 2.5 — Company & hiring-intent research (MANDATORY, before drafting)
Research **why this company is hiring for this role now**: hiring trigger (project, regulation, funding, M&A, launch), strategic focus (recent press/earnings), industry trend driving the headcount, what the department name signals, competitive pressure. Synthesize into a "Hiring Intent Research" section in `notes.md` (facts + confidence + unknowns + how it shaped the resume/letter). If inconclusive, say so and tailor from the JD — **do not fabricate a hiring narrative.**

### Step 2.75 — Fact-correction protocol (whenever a fact is corrected mid-session)
1. Correct it at the source in `experience-bank.md`; log in `changelog.md`. 2. Grep the working resume for the old term; fix every occurrence. 3. Same for the cover letter. 4. State: "Correction propagated to: experience-bank ✓ | resume [N] ✓ | cover letter [N] ✓". Never defer this.

### Step 3 — Select base variant
Match the JD to a base: **engineering** (primarily technical), **sales-bd** (primarily commercial), or **hybrid** (values both). State which and why (1 sentence).

### Step 4 — Gap analysis (no skipping)
For every required skill/experience in the JD: **COVERED** (in experience-bank with evidence → use), **IMPLIED** (adjacent exists but the exact term isn't → **PAUSE and ask** the user whether they have direct experience; add to experience-bank only if confirmed), **MISSING** (no evidence → note as an interview-prep gap in `notes.md`). **Do not fabricate. Do not imply.**

### Step 5 — Metrics check (no skipping)
For any bullet that could carry a metric but shows none: check experience-bank; if absent and it's a key bullet, **ask** for an approximate figure; if none available, write it qualitatively — never invent a number.

### Step 6 — Draft the resume
Header (name, designation, city/province, phone, email, LinkedIn) · Summary (3–4 lines, JD-tailored, noun-phrase openers, no "I") · optional single-line Core Competencies (no tables/columns) · Experience (select base bullets that match; inject JD keywords into existing bullets without distorting meaning; respect `[claim:]` tags) · Education (order by relevance to the role) · Certifications · Skills (JD-filtered) · Languages · Publications (technical roles only).

### Step 7 — Lint (against `best-practices.md`)
Strong-verb starts (reject "responsible for/helped/involved in") · ≥60% bullets quantified · ≤2 lines/bullet · ≤2 pages · no duplicate language · single-column, no tables/columns/text-boxes/images · 15–25 JD keywords present · LinkedIn present · no PII (street address/DOB/photo) · no AI-detection red flags (leveraged/spearheaded/synergies/robust + uniform sentence structure) · spot-check 3 metrics against experience-bank. Fix critical failures before continuing.

### Step 7.5 — Six-persona critique
Re-read through six readers, rate each 1–10 on: Fit-to-JD · Keyword placement · Specificity · Authority (verbs match `[claim:]` scope) · Readability · Differentiation · Authenticity (reads human) · Coverage of Step-4 gaps.
1. **ATS parser** — high-weight keywords in summary + top 3 bullets, not buried.
2. **Recruiter (6-sec scan)** — summary + top role + top 2 bullets convey fit; would they advance it?
3. **Hiring manager** — lead bullets address the Step-2.5 "why now."
4. **Technical peer** — claims specific enough to survive a deep-dive.
5. **Skeptical executive** — every claim passes "so what?" (business impact, not activity).
6. **Undersell-counterweight** — many strong candidates systematically *undersell* on paper (see your `profile.md` §5 self-assessment). This reader asks: *what would my natural framing leave out that this hiring manager needs to see?* Watch for a rare strength buried in the summary, decisive judgment flattened into "collaborated," or authority verbs downgraded below the true `[claim:]` scope — and check the framing tier (below).
Output a 6×8 matrix + top-3 fixes in `notes.md`; any score ≤5 → fix and re-critique that section. Add a **tier-alignment line**: state the role's tier (per `../career-advisor/references/fit-and-energy.md`) and the tier the resume currently projects — they must match.

### Step 7.6 — Weighted ATS Match Score
```
score = 0.40·required_coverage + 0.20·nice_to_have_coverage + 0.20·quantification_rate
      + 0.10·completeness + 0.10·keyword_distribution      (×100 = %)
```
required_coverage = Σ weights≥6 present / Σ all weights≥6 · nice_to_have = Σ weights 4–5 present / Σ all 4–5 · quantification = bullets-with-metric / total · completeness = all core sections present · distribution = keywords across summary AND ≥2 experience entries. **Bands:** ≥85 submit · 70–84 revise (a high-weight keyword likely missing from summary/top bullets) · <70 reassess base choice or whether the fit gate should have stopped this. Log in `notes.md`.

### Step 8 — Cover letter
From the same JD parse + hiring-intent research: open by naming the role/company + one hook tied to their current situation · body 1 = most relevant quantified experience · body 2 = a differentiator or second experience · close = the hiring *moment* (why this role now, why you) + call to action. 250–400 words, 3–4 paragraphs, written as a **markdown file** (`[Company]_[Role]_cover_letter.md`).

**Step 8.5 — Tier framing check (before lint):** classify the role's tier per `../career-advisor/references/fit-and-energy.md`, then match the letter's energy to it. Tier 1 → founder/principal energy ("built/owned/decided," speaks as a peer, closes by naming the opportunity). Tier 2 → senior-operator energy ("led/expanded/negotiated"). Tier 3 → honest specialist framing + explicit bridging logic in the close. **Auto-rewrite** deferential/permission-asking openers ("I would love the opportunity…", "I am eager to learn…", "I am writing to humbly apply…") on Tier 1/2 roles. **Cover-letter lint:** every claim traceable to experience-bank/resume · no named entity contradicting the resume · metrics match experience-bank exactly · no unearned superlatives · no generic openers · not a resume restatement · no fabricated market claims · direct, not deferential.

### Step 9 — Export
Create `data/applications/[YYYY-MM-DD]_[Company]_[Role]/` with: resume `.md/.docx/.pdf`, cover letter `.md/.docx/.pdf`, `notes.md` (tailoring decisions, gaps, keyword table, persona matrix, ATS score, comp flag), `jd_snapshot.md` (full JD archived). Use `scripts/generate_resume.py` and `scripts/generate_coverletter.py`. Present a brief summary: base used + why, top-3 tailoring decisions, gaps, unconfirmed metrics, ATS score.

### Step 10 — End-of-application verification checklist
Report each ✓/✗: named-entity consistency (resume↔experience-bank↔cover letter) · metric integrity (spot-check 5; no cover-letter-only figures) · claim authority (no verb exceeds its `[claim:]` tag; cover letter doesn't inflate beyond resume) · completeness (comp section, interview-prep notes per gap, jd_snapshot, LinkedIn resolves) · score & critique (ATS ≥70 or override; no unaddressed ≤5) · both `.docx` and `.pdf` render cleanly. Any ✗ → fix before presenting.

---

## WORKFLOW 2: UPDATE THE MASTER EXPERIENCE BANK
When the user reports something new: capture it in their words → categorize (new role / scope change / achievement / skill / project / new metric) → ask only the clarifications needed to make it verifiable (dates, figures as exact-or-range, named entities, their contribution vs. team → sets claim strength, any confidentiality concern), batched → propose the exact experience-bank entry (section, bullets, claim tag) → on approval, write it tagged `[VERIFIED + date]`, log in `changelog.md`, resolve any matching gap, and offer to regenerate the base variants. **Never** add a metric or upgrade claim authority without explicit confirmation.

## WORKFLOW 3: REFRESH BEST PRACTICES
When asked, or every 90+ days: research current ATS behavior + format norms + AI-detection trends (Jobscan, Teal, LinkedIn Talent Solutions) → diff against `best-practices.md` → propose line-by-line updates → on approval, update + log. Also prompt the user to refresh their current-role metrics (they usually grow).

---

## INTEGRITY RULES (cannot be bypassed)
1. **No fabrication.** Every claim traces to a verified line in experience-bank.md. Not there → ask before writing.
2. **No metric invention.** Unconfirmed metric → qualitative framing, never a made-up number.
3. **No upgrading claim authority** beyond the `[claim:]` tag without confirmation.
4. **Confidential/NDA names** stay as descriptors in output — see the experience-bank "Confidential names" mechanism.
5. **Track corrected facts.** If a figure was ever wrong, record the correction in experience-bank's integrity note so it's never reused. *(Example pattern: a draft once claimed a "$50M pipeline" that was actually ~$5M — log the real number so no future draft repeats the inflation.)*
