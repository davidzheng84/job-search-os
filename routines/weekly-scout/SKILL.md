---
name: weekly-job-scout
description: Run a scheduled, diff-first scan of a user's chosen employers and job boards, evaluate only new or changed roles against profile.md, and produce a private weekly brief. Use for recurring job-market monitoring; never apply or contact anyone automatically.
---

# Weekly Job Scout

Produce a small, high-signal list of new roles. Do not maximize listing volume.

## Inputs

- `profile.md`
- `routines/weekly-scout/watch-list.md` copied from `watch-list.example.md`
- `routines/weekly-scout/scout-state.json` copied from `scout-state.template.json`
- Previous briefs in `data/scout/`

## Fetch ladder

For each configured source, use the cheapest reliable method:

1. Official ATS or careers API when available.
2. Server-rendered careers/search page.
3. Sitemap or structured job feed.
4. A permitted headless browser such as Playwright, Puppeteer, or the browser tool supplied by the user's agent.

Respect robots rules, terms, rate limits, and authentication boundaries. Do not bypass CAPTCHAs or access controls. If a source blocks automation, record it as blocked and continue.

## Workflow

1. Read the inputs and validate that the search is active. If `enabled` is false, exit with a one-line status.
2. Fetch each source and normalize: stable ID, employer, title, location, URL, posted/updated date, compensation, and short description hash.
3. Diff against `scout-state.json`. Re-score only new or materially changed postings.
4. Apply `profile.md` hard gates. For survivors, use the career-advisor scoring rubric and Block G legitimacy screen. Mark missing evidence as unknown.
5. Grade:
   - **A:** high fit and ready for a full `screen`.
   - **B:** plausible; one or two questions to resolve.
   - **C:** opportunistic, material trade-offs.
   - **D/F:** gate failure, low probability, or legitimacy concern.
6. Check application aging only if `data/job-tracker.md` exists. Do not infer rejection from silence alone.
7. Write `data/scout/brief_YYYY-MM-DD.md` with the diff, top three actions, blocked sources, and counts.
8. Update `scout-state.json` atomically only after the brief is complete.

## Output rules

- Lead with what changed since the last run.
- Show at most ten roles in detail; summarize the rest by grade.
- Recommend `career-advisor screen <URL>` for A/B roles.
- Never tailor a resume, submit an application, send a message, or change an external account.
- Keep all state local and git-ignored.
