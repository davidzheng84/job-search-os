# job-search-os

**An open-source AI career *decision* system — not another apply-bot.**

Most AI job tools optimize the wrong verb: *apply*. They spray more applications, auto-fill more forms, generate more resumes. job-search-os optimizes **decide** — whether a role is even worth your time, whether it fits who you are, whether the posting is real, and how to present yourself when it is. It runs inside the AI coding CLI you already use (Claude Code, Codex, Gemini CLI, OpenCode), keeps all your data local, and never submits anything on your behalf. You stay in the loop; the AI does the judgment-heavy prep.

Built by a senior operator to run a real, selective job search — the kind where sending 300 applications is the *failure* mode, not the goal.

---

## Why this is different

| Most AI job tools | job-search-os |
|---|---|
| Maximize applications sent | Minimizes wasted applications — screens **before** you apply |
| Keyword-match a JD to your resume | Scores the role across **10 weighted dimensions** (comp, stability, AI-exposure, fit, novelty, energy cost, …) with hard/soft gates |
| Assume every posting is real | **Block G** two-axis legitimacy screen — flags scams *and* ghost jobs before you spend an hour tailoring |
| One-size resume tailoring | ATS lint + weighted match score + a six-persona critique, under a **zero-fabrication** contract |
| "Good luck in the interview" | A STAR+ story bank, scored mock interviews, and structured debriefs |
| Auto-submit (and hope) | **Human-in-the-loop by design.** The AI recommends; you decide and click. |

The core idea: *companies use AI to screen candidates; almost nobody gives candidates AI to screen companies back — and screening companies back is the actual edge for an experienced candidate.*

## What's inside

**Skills** (`.agents/skills/`)
- **career-advisor** — the strategic layer. Should you even apply? A weighted decision matrix, AI-exposure gating, personality/energy-fit tiers, a "novelty half-life" year-2-boredom check, a success-probability gate, a down-level penalty, and the **Block G** scam/ghost-job screen.
- **resume-forge** — tactical ATS resume + cover-letter generation from a verified experience bank, with a zero-fabrication integrity contract, ATS lint, and a weighted match score.
- **interview-prep** — STAR+ story bank, role-specific question banks, scored mock interviews, and post-interview debriefs.

**Routines** (`routines/`) — optional scheduled agents
- **weekly-scout** — scans your target companies' career portals (ATS APIs + a headless-browser fallback for anti-bot walls), grades each new posting A–F, and writes a diff-first weekly brief.
- **quarterly-refresh** — re-pulls market/AI-exposure intel and checks whether your target roles are drifting.

## Quickstart

```bash
git clone https://github.com/davidzheng84/job-search-os.git
cd job-search-os
cp profile.template.md profile.md    # then fill it in (see comments inside)
```

PowerShell equivalent:

```powershell
git clone https://github.com/davidzheng84/job-search-os.git
Set-Location job-search-os
Copy-Item profile.template.md profile.md
```

Create the private working files (all are git-ignored):

```bash
cp .agents/skills/resume-forge/experience-bank.template.md \
   .agents/skills/resume-forge/experience-bank.md
cp .agents/skills/interview-prep/story-bank.template.md \
   .agents/skills/interview-prep/story-bank.md
```

```powershell
Copy-Item .agents/skills/resume-forge/experience-bank.template.md .agents/skills/resume-forge/experience-bank.md
Copy-Item .agents/skills/interview-prep/story-bank.template.md .agents/skills/interview-prep/story-bank.md
```

Fill `profile.md` first. Build the experience and story banks with your AI assistant; never copy Steve's fictional facts into your own files.

## Add to Codex

Codex discovers repository skills automatically from `.agents/skills/`.
See OpenAI's current [Build skills documentation](https://developers.openai.com/codex/skills/) for the supported locations and invocation model.

1. Open this cloned folder as your workspace in the Codex desktop app or IDE extension, or launch Codex CLI from the repo root:

   ```bash
   cd job-search-os
   codex
   ```

2. If the three skills do not appear, restart Codex.
3. Invoke a skill explicitly with its `$` name:

   ```text
   Use $career-advisor to screen this job before I apply: <URL or pasted JD>
   Use $resume-forge to tailor my resume for this role using only verified claims.
   Use $interview-prep to prepare a hiring-manager interview for <application-slug>.
   ```

For user-wide installation, copy the three folders from `.agents/skills/` to `~/.agents/skills/`. Still run the skills from a private workspace containing your `profile.md` and `data/` folder so outputs stay together.

## Add to ChatGPT

ChatGPT supports the same Agent Skills format, but it does not discover this
repository's `.agents/skills/` folder automatically.

1. In ChatGPT, select your profile icon, then **Skills**.
2. Select **Create** and then **Upload from your computer**.
3. Upload each skill you want from `.agents/skills/`: `career-advisor`,
   `resume-forge`, and `interview-prep`.
4. Confirm the skills appear under **Installed**, then invoke them by name:

   ```text
   Use $career-advisor to screen this job before I apply: <URL or pasted JD>
   Use $resume-forge to tailor my resume for this role using only verified claims.
   Use $interview-prep to prepare a hiring-manager interview for <application-slug>.
   ```

Personal Skills availability depends on your ChatGPT plan and workspace settings.
They must be added separately on desktop and web/mobile; they do not currently
sync between those surfaces. See OpenAI's current
[Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
instructions.

Keep `profile.md`, experience history, application files, and interview notes in
a private workspace or private ChatGPT Project. Do not upload personal career data
to a public/shared Project. This repository is not a published plugin, so
organization-wide distribution is outside its current scope.

## First workflow

```text
Use $career-advisor to screen this role: <paste a job URL or JD>
```

It reads `profile.md`, screens the role (fit + gates + Block G legitimacy), and writes a decision memo under `data/decisions/`. If it says apply, hand off to `$resume-forge`; before the interview, use `$interview-prep`.

> First time? Fill `profile.md` by chatting with your assistant—paste your resume and answer a few questions, then verify every fact before saving. The repository sends nothing by itself; your data is handled by the AI product and connectors you choose, under their own privacy terms.

## Design principles

- **Decide before you apply.** The scarce resource for a serious candidate is judgment and time, not application volume.
- **Human-in-the-loop.** No auto-submit, ever. Dodges the anti-bot arms race, spray-quality, and the legal gray zone in one move.
- **Local-first.** Your profile, memos, and history are plain Markdown/JSON on your machine. No cloud, no account, no telemetry. There is no job-search-os service and there won't be one.
- **Opinionated, but yours.** The rubrics encode a strong point of view about senior-candidate fit — and every value is in `profile.md`, so you can retune or delete what doesn't fit you.
- **Bring your own model + browser.** Runs on whatever AI coding CLI you use; the scout's anti-bot tier uses any headless browser (Playwright/Puppeteer).

## Why I built it

I work at the seam between the technical and the commercial — industrial automation, sales, business development. I'm not a full-time software engineer, but I've hired and been hired enough to know how the game actually works in 2026.

When I ran my own search, I didn't want to send 300 applications. I wanted to send 15 good ones. The hard part of a senior search isn't writing resumes faster — it's **judgment**: which roles are even worth it, which will bore me by year two, which "openings" aren't real, and how to walk into the room already prepared. Tooling for the *volume* problem is everywhere. Tooling for the *judgment* problem barely exists.

So I built the system I wished I had — a set of AI skills that do the judgment-heavy prep and leave the deciding to me. I used it to screen roles instead of spraying them, and it helped me choose the one I took.

I'm open-sourcing it because the asymmetry it closes shouldn't be a private advantage: companies have AI to screen you; you should have AI to screen them back. Fork it, fill in your profile, make it yours.

— David Zheng

## License

MIT — see [LICENSE](LICENSE). Use it, fork it, make it yours.

Created by **David Zheng**. If it helps you, a star is appreciated.
