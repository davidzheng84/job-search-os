# Block G — Posting Legitimacy & Scam Screen

Answers one question before any fit scoring or resume tailoring:

> **Is this posting legitimate, active, and safe to engage with?**

Two orthogonal screens:
- **Scam screen** — is this a fraudulent posting / fake recruiter / money-or-data harvest? (Protects your identity, money, and PII.)
- **Ghost screen** — is this a real employer but *not a genuine current opening* (evergreen pipeline-builder, never-filled req, posted during a freeze)? (Protects your time.)

Output is a **legitimacy verdict** + a **0.0–5.0 legitimacy score**. Both axes are reported; neither masks the other. <4.0 = do not engage without resolving the flags.

---

## How to use

- **career-advisor `screen`:** run as Step 3.5 (after hard gates, before scoring). A `LIKELY SCAM` verdict is a hard stop — do not score, do not tailor, do not send any PII. A `GHOST` verdict caps Success Probability and biases the recommendation toward "Pass" unless corroborated.
- **weekly-scout:** the "Posting Legitimacy" dimension uses this module. Scam tells force a Clear-No (logged, not surfaced); ghost tells require a corroborating signal before the posting can grade above C.
- **Calibrate to where you sit.** A senior candidate applying mostly to known large employers through real ATSes has structurally low scam risk but real *ghost*-job risk (senior candidates get ghosted a lot). An entry-level, newcomer, or urgently-searching candidate is the primary *scam* target — weight the scam axis heavily. Same module, different emphasis.

---

## AXIS 1 — Scam screen

### G1. Kill-switches (ANY one present → verdict = LIKELY SCAM, score ≤ 1.0, STOP)
Not "points." Any single one ends the screen. Do not apply, reply, or send documents.
- **Money flows toward you, then back out.** Any request to pay for equipment, training, software, a "starter kit," certification, or a background check; any "we'll mail you a cheque to buy your home-office gear" (overpayment / fake-cheque fraud); any gift-card or crypto request.
- **Bank / government ID requested before a real offer.** Asking for a national ID/SIN/SSN, full banking / void cheque, date of birth, or a passport/licence scan during *application or early screening*. Legitimate employers collect these only at onboarding, after a signed offer.
- **Hire with no real interview.** A written offer before any substantive interview, or an "offer" after a 5-minute chat.
- **Off-platform-only contact.** Interview conducted *only* over Telegram / WhatsApp / Signal / a text-only chat, especially from a "hiring manager" who never appears on camera.

### G2. Soft scam signals (count them; 2+ → SUSPECT, 4+ → treat as LIKELY SCAM)
**Identity / contact:** recruiter uses a free email instead of a corporate domain · sender domain is a **typosquat** of a real company (check it character-by-character) · recruiter's profile is brand-new, few connections, no history, or a reverse-image-able stock/AI photo · the "company" has no real web/social footprint.
**Process / content:** comp is implausible for the work · JD is vague, generic, or visibly copy-pasted/scraped with the name swapped · spelling/grammar errors in official-looking messages · high-pressure urgency ("decide today," "start tomorrow") · the application redirects off the company's real ATS to a third-party form collecting heavy PII.
**Verification (decisive):** **can you find this exact req on the company's *official* careers site / ATS?** If it exists on an aggregator/DM but NOT on the employer's own careers page or a known ATS (`*.myworkdayjobs.com`, `boards.greenhouse.io`, `jobs.lever.co`, `*.ashbyhq.com`), treat it as unverified → SUSPECT until confirmed. Apply through the official posting, never the aggregator/DM link.

### G3. Scam verdict
| Condition | Verdict | Score |
|---|---|---|
| Any G1 kill-switch | **LIKELY SCAM** | ≤ 1.0 |
| ≥4 G2 signals | **LIKELY SCAM** | ≤ 1.5 |
| 2–3 G2 signals | **SUSPECT** | 2.0–3.0 |
| 0–1 G2 signals AND req verified on official ATS | **LEGIT (scam axis)** | 4.0–5.0 |

---

## AXIS 2 — Ghost-job screen

A *ghost job* is a posting from a real employer that isn't a genuine, fillable opening right now. It wastes a senior candidate's most expensive resource: tailored-application + interview-prep time.

### Ghost signals (count them)
- **Age:** posting visibly >60 days old (>90 = strong), no "updated" date.
- **Evergreen language:** "always looking for talented people," "join our talent community," "future opportunities," no specific team/manager/start date.
- **Repost churn:** same title reposted every few weeks over months, or posted across many cities with identical text.
- **Freeze/layoff contradiction:** the company announced a hiring freeze, layoffs, or a bad quarter in the last 90 days but the req is still up.
- **ATS absence / aggregator-only:** appears on boards but not on the company's own careers page.
- **No named hiring manager / perpetual "open until filled"** with no close date across multiple checks.

### Ghost verdict
| Condition | Verdict | Effect |
|---|---|---|
| 0–1 ghost signals | **ACTIVE** | proceed |
| 2–3 ghost signals | **GHOST-SUSPECT** | require ≥1 corroborating signal of a real opening (recent company news implying the hire, a named recruiter actively working it, an employee's post, a stated close date) before tailoring. Cap Success Probability. |
| ≥4 ghost signals, no corroboration | **GHOST** | don't invest tailoring/prep time; log and skip. Scout: cannot grade above C. |

---

## Combined legitimacy score & output

**Legitimacy score = min(scam-axis, ghost-axis)** on 0.0–5.0. The weaker axis governs.
- **≥ 4.0 — LEGIT:** real, active, safe. Proceed to fit scoring.
- **3.0–3.9 — VERIFY FIRST:** one or two soft flags. Resolve them (usually the official-ATS check) before tailoring.
- **< 3.0 — DO NOT ENGAGE:** SUSPECT/SCAM or uncorroborated GHOST. `screen`: hard stop / recommendation = Pass.

**Required output block:**
```
Block G — Legitimacy: {LEGIT | VERIFY FIRST | SUSPECT | LIKELY SCAM | GHOST} — score {0.0–5.0}
  Scam axis:  {LEGIT | SUSPECT | LIKELY SCAM} — {kill-switch hit, or "N G2 signals: ..."}
  Ghost axis: {ACTIVE | GHOST-SUSPECT | GHOST} — {N ghost signals: ...}
  Verified on official ATS: {yes — URL | no | n/a}
  Action: {Proceed | Verify <what> before tailoring | Do not engage — <reason>}
```

## Verification action ladder (cheapest first)
1. **Find the req on the employer's official careers site / known ATS.** Highest-value check. Apply there.
2. **Inspect the sender domain and recruiter identity** — corporate email? real profile with history/mutuals?
3. **Cross-reference recent company events** (freeze, layoffs, funding, contract win) — does a real hiring need exist now?
4. **Look for a named hiring manager / team / close date.** Absent across two checks → ghost-lean.
5. **Never send national ID, banking, or government documents before a signed written offer.** No exceptions.

## Design notes
- **Two axes, not one.** "Is it a scam?" and "is it a real opening?" fail differently and need different responses (protect self vs. protect time). Collapsing them hides signal.
- **Kill-switches over points.** A polished scam is still a scam — the money-toward-you and PII-before-offer tells should hard-stop regardless of how clean the rest looks.
- **The ATS-verification test is the workhorse** — it resolves most of both scam and ghost ambiguity in one step.
