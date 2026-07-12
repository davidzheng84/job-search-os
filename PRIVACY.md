# Privacy & Data

**Short version: your data never leaves your machine, except to the AI provider you already chose.**

job-search-os is a local-first toolkit. There is no hosted service, no account, no telemetry, no analytics, and no "job-search-os cloud." Every file it produces — your profile, decision memos, resumes, interview notes, scout state — is plain Markdown/JSON written to your own disk.

## What lives where

- **`profile.md`** — your personal profile (identity, target roles, gates, working style). You create it from `profile.template.md`. It is git-ignored by default so you don't accidentally publish it.
- **`data/`** — everything the tools generate about your real search (decision memos, applications, tracker, interview debriefs, scout state). Git-ignored by default.
- **`.agents/skills/`, `routines/`, `examples/`** — the shipped framework and a fictional example. These are the public, shareable parts. They contain **no real personal data** — every illustrative example uses a fictional persona ("Steve").

## What leaves your machine

Only the text you feed your AI coding CLI (a job description, your profile context) goes to whatever model/provider that CLI is configured to use — exactly as it would for any other prompt you run there. job-search-os itself sends nothing anywhere.

## The scout and the web

The optional `weekly-scout` routine fetches public job postings from company career pages and ATS APIs, and can use a headless browser (that you supply) for sites that block plain fetches. It reads public pages; it does not submit anything or log into anything on your behalf.

## Contributing / forking safely

If you fork this and want to share your changes, keep `profile.md` and `data/` out of your commits (they're git-ignored for this reason). The framework files are the shareable part; your search data is not.
