---
name: interview-prep
description: Prepare for job interviews with a verified STAR+ story bank, role-specific briefs, scored mock interviews, and structured debriefs. Use when the user has an interview, wants to practice behavioral or technical questions, needs help building stories from real experience, or wants to learn from a completed interview.
---

# Interview Prep

Prepare truthful, specific answers from the user's real history. Never invent an employer, result, metric, responsibility, or customer.

## Required workspace files

- `profile.md` — goals, constraints, working style, and positioning.
- `.agents/skills/resume-forge/experience-bank.md` — verified career facts. If absent, use a user-provided resume and label every unverified claim.
- `.agents/skills/interview-prep/story-bank.md` — reusable STAR+ stories. Create it from `story-bank.template.md`.
- `data/applications/<slug>/` — job description, resume, notes, briefs, and debriefs.

If a required personal file is missing, stop and help create it. Do not substitute the fictional Steve example.

## Commands

### `kickoff`

Build or expand the story bank.

1. Read `profile.md`, the experience bank, `references/question-bank.md`, and `references/known-narratives.md`.
2. Identify coverage gaps across leadership, conflict, failure, ambiguity, influence, customer, technical depth, ethics, and change.
3. Interview the user one story at a time. Ask for situation, stakes, personal responsibility, actions, result, learning, and verification.
4. Write a 60–90 second spoken version plus follow-up evidence. Tag claim strength and competencies.
5. Save only user-confirmed facts to `story-bank.md`.

### `prep <application-slug>`

1. Read the job description, tailored resume, company notes, profile, story bank, and `references/known-narratives.md`.
2. Research the current company, interviewer, hiring trigger, and interview format when web access is available. Date and cite the research.
3. Predict the 8–12 highest-probability questions using `references/question-bank.md`.
4. Map each question to the strongest verified story. Flag uncovered questions instead of inventing an answer.
5. Draft a concise opening, role thesis, story map, technical refresh list, questions to ask, risk narratives, and logistics.
6. Write `templates/interview-brief.md` to `data/applications/<slug>/interview-prep/brief.md`.

### `mock <application-slug>`

1. Read the brief, rubric, story bank, and coaching notes.
2. Ask one question at a time. Do not reveal the scoring target before the answer.
3. Probe vague claims, missing ownership, unsupported metrics, and weak results as a real interviewer would.
4. Score each answer on the six dimensions in `references/rubric.md` and give one high-leverage correction.
5. End with patterns, not a flood of line edits. Update no verified source file without confirmation.

### `debrief <application-slug>`

1. Capture the interview stage, interviewers, questions, user's answers, signals, surprises, and next steps.
2. Separate observed evidence from interpretation.
3. Score performance with the rubric and update story use counts/strength only when the user confirms.
4. Write `templates/debrief.md` to `data/applications/<slug>/interview-prep/debrief_YYYY-MM-DD.md`.

## STAR+

- **Situation:** only the context needed to understand the stakes.
- **Task:** the user's responsibility and constraints.
- **Action:** first-person decisions and behavior; this should be the longest section.
- **Result:** verified outcome, including what did not work.
- **Plus:** learning, earned principle, and why it matters for the target role.

## Guardrails

- Respect claim-strength tags from the experience bank.
- Keep confidential parties generic using the experience bank's descriptor table.
- Never advise deception about gaps, termination, compensation, or work authorization.
- Do not send follow-ups or contact interviewers without explicit user approval.
- Do not over-script. Optimize for a clear spoken answer that still sounds like the user.
