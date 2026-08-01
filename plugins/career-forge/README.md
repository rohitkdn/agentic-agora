# career-forge

A universal AI agentic plugin for the job hunt. Provides **skills** that create career
documents (resume, cover letter) and **global agents** that every skill reuses:
`ghostwriter` (removes AI-ness) and `typesetter` (renders LaTeX → PDF).

**What ports, and what's Claude-native.** The *content* — every skill body, agent, and
command — is plain Markdown and runs anywhere. Claude Code consumes it as **native
primitives** (auto-invoked skills, `/`-slash commands, subagents). Other harnesses (Codex
CLI, Cursor, OpenCode, Gemini CLI, Copilot) don't have those primitives; they read the same
content as **instructions** via the repo-root [`AGENTS.md`](../../AGENTS.md) and follow the
referenced `SKILL.md` files. So the capabilities port; the invocation mechanism differs by
host. The manifest (`.claude-plugin/plugin.json`) and marketplace files are host-specific by
design.

> 📊 **See [workflows.md](workflows.md)** for a diagram + walk-through of every workflow.

## Requirements

The plugin itself is pure Markdown, but two agents shell out to external tools for the
LaTeX→PDF path:

- **`pdflatex`** (a TeX distribution — TeX Live / MacTeX / MiKTeX) — used by the
  `typesetter` agent to compile resumes and cover letters.
- **`pdftotext` / `pdfinfo`** (from **poppler**) — used by the `ats-reviewer` agent to
  parse a PDF the way an ATS would and to check the page count.

Both degrade gracefully: without `pdflatex`, `typesetter` returns the `.tex` source plus
compile instructions instead of a PDF; without poppler, `ats-reviewer` reviews the `.tex`/
text directly. Install them for the full experience:

```bash
# macOS
brew install --cask mactex-no-gui   # or basictex
brew install poppler
```

## Structure

```
career-forge/
├── .claude-plugin/
│   └── plugin.json          # Plugin manifest (name, version, metadata)
├── LICENSE                  # MIT
├── skills/                  # One folder per skill; templates live WITH their skill
│   ├── resume-architect/
│   │   ├── SKILL.md
│   │   ├── references/            # input-handling, discovery, memory
│   │   └── templates/resume.tex
│   ├── cover-letter-architect/
│   │   ├── SKILL.md
│   │   └── templates/cover-letter.tex
│   ├── resume-optimizer/         # tailors the saved resume to a JD (reuses resume.tex)
│   │   └── SKILL.md
│   ├── cover-letter-optimizer/    # tailors a cover letter to a JD (reuses cover-letter.tex)
│   │   └── SKILL.md
│   ├── ats-review/               # scores any doc for ATS compatibility (+ fix loop)
│   │   └── SKILL.md
│   ├── hiring-panel-reviewer/             # multi-persona human review (+ implement→optimize loop)
│   │   └── SKILL.md
│   ├── recruiter-brief/          # persist logistics/comp/prefs for recruiter replies
│   │   └── SKILL.md
│   ├── message-composer/         # draft emails / LinkedIn / WhatsApp (reply or new)
│   │   ├── SKILL.md
│   │   └── references/guidelines.md
│   ├── question-answerer/        # answer shared questions (forms, questionnaires) from memory
│   │   ├── SKILL.md
│   │   └── references/answer-patterns.md
│   ├── voiceprint/               # profile the user's communication style → memory
│   │   └── SKILL.md
│   ├── intro-script/             # round-tailored "tell me about yourself" in the user's voice
│   │   ├── SKILL.md
│   │   └── references/rounds.md
│   └── humanize/                 # standalone AI-ness stripper (skill form of ghostwriter)
│       └── SKILL.md
├── agents/                  # GLOBAL agents — shared across all skills
│   ├── ghostwriter.md       # strips AI-ness, humanizes to the target function's voice
│   ├── typesetter.md        # fills a template, compiles, verifies (LaTeX → PDF)
│   ├── ats-reviewer.md      # scores ATS compatibility/keyword match; prioritized fixes
│   └── panelist.md          # one hiring persona's review: Score/Good/Bad/Suggestions
├── commands/                # slash commands, each cf-<verb>-<noun> → invokes its skill
│   ├── cf-build-resume.md
│   ├── cf-write-cover-letter.md
│   ├── cf-optimize-resume.md
│   ├── cf-optimize-cover-letter.md
│   ├── cf-check-ats.md
│   ├── cf-hiring-panel-review.md
│   ├── cf-save-brief.md
│   ├── cf-compose-message.md
│   ├── cf-answer.md
│   ├── cf-capture-voice.md
│   ├── cf-write-intro.md
│   └── cf-humanize.md
└── README.md
```

**Naming convention:** skills are **nouns** (`resume-architect`, `message-composer`),
commands are **`cf-<verb>-<noun>` actions** (`cf-build-resume`, `cf-compose-message`) —
verb-only where the object is just whatever the user pastes (`cf-answer`, `cf-humanize`). The
`cf-` prefix plus the verb form keeps a command visually distinct from its skill in a host's
`/` menu — no more confusing near-duplicates. In Claude Code the full invocation is
`career-forge:cf-<verb>-<noun>`.

Agents are global (any skill can invoke them). Templates are skill-specific (each skill
owns its own).

## Commands

| Command | Triggers | Usage |
|---------|----------|-------|
| `career-forge:cf-build-resume` | `resume-architect` | `career-forge:cf-build-resume`, or `career-forge:cf-build-resume <resume path/text · repo path · target role>` |
| `career-forge:cf-write-cover-letter` | `cover-letter-architect` | `career-forge:cf-write-cover-letter`, or `career-forge:cf-write-cover-letter <job description · company>` |
| `career-forge:cf-optimize-resume` | `resume-optimizer` | `career-forge:cf-optimize-resume <job description text/url · company>` |
| `career-forge:cf-optimize-cover-letter` | `cover-letter-optimizer` | `career-forge:cf-optimize-cover-letter <job description text/url · company>` |
| `career-forge:cf-hiring-panel-review` | `hiring-panel-reviewer` | `career-forge:cf-hiring-panel-review <resume or cover-letter>` `[+ job description]` — multi-persona Score/Good/Bad/Suggestions |
| `career-forge:cf-check-ats` | `ats-review` | `career-forge:cf-check-ats <document>` `[+ job description]` — ATS scorecard + fixes |
| `career-forge:cf-save-brief` | `recruiter-brief` | `career-forge:cf-save-brief` — save notice/comp/preferences for recruiter replies (all optional) |
| `career-forge:cf-compose-message` | `message-composer` | `career-forge:cf-compose-message <message to reply to · or describe a new one>` — drafts email/LinkedIn/WhatsApp |
| `career-forge:cf-answer` | `question-answerer` | `career-forge:cf-answer <paste the questions>` `[+ company/role]` — per-question answers from profile + brief |
| `career-forge:cf-capture-voice` | `voiceprint` | `career-forge:cf-capture-voice` — profile how you communicate so drafts sound like you |
| `career-forge:cf-write-intro` | `intro-script` | `career-forge:cf-write-intro <role · round>` — round-tailored "tell me about yourself" in your voice |
| `career-forge:cf-humanize` | `humanize` skill | `career-forge:cf-humanize <text or file path>` — strips AI-ness from any text, context-free |

Arguments are optional — run a command bare and the skill will ask for what it needs.
Each command invokes its matching skill (e.g. `cf-build-resume` → the `resume-architect`
skill, `cf-compose-message` → `message-composer`).

## Workflows

Each workflow — the shared `ghostwriter → typesetter → ats-reviewer` render chain, the
JD-tailoring flows, the review loops, the render gates, and the no-target→architect
redirects — is diagrammed and explained in **[workflows.md](workflows.md)**.

## Data store (career-forge memory)

The plugin persists the user's career profile and generated documents under
`~/.career-forge/` (falls back to `./career-forge-data/` if home isn't writable):
`profile.md` (one master profile, reused across sessions), `recruiter-brief.md`
(sensitive job-search logistics/comp/preferences), `voiceprint.md` (the user's
communication style), `outputs/` (generated `.tex` + `.pdf`), and `index.md`. This is the
plugin's own store, separate from Claude Code's assistant memory. See
[skills/resume-architect/references/memory.md](skills/resume-architect/references/memory.md).

## Skills

| Skill | Purpose |
|-------|---------|
| `resume-architect` | Role-calibrated interview → LaTeX resume of the user's chosen length (default 2 pages); repos mined for technical roles only |
| `cover-letter-architect` | One-page cover letter from the stored profile |
| `resume-optimizer` | Tailor the saved resume to a specific JD/company; gap-analysis + grill; base profile stays canonical |
| `cover-letter-optimizer` | Tailor a cover letter to a specific JD/company; the cover-letter counterpart to resume-optimizer |
| `ats-review` | Score any resume/cover letter for ATS compatibility (+ keyword match vs a JD); analyze → fix → re-score loop; context-free |
| `hiring-panel-reviewer` | Review a resume/cover letter from a role-derived panel of hiring personas; Score/Good/Bad/Suggestions + implement→grill→optimize loop |
| `recruiter-brief` | Persist job-search logistics — notice period, current/expected comp, reason for leaving, work auth, location/remote, targets; all optional, stored locally for recruiter replies |
| `message-composer` | Draft emails / LinkedIn / WhatsApp messages — reply to received ones (exactly what's asked) or compose new ones; uses profile + recruiter-brief; humanized; drafts only, never sends |
| `question-answerer` | Answer questions the user was asked (application forms, screening questionnaires, HR/referral forms, take-homes) from profile + recruiter-brief; classifies and sources each question, gates sensitive/compliance/EEO ones, humanized; structured per-question output; drafts only |
| `voiceprint` | Profile the user's communication style (tone, rhythm, vocabulary, phrasing) via text or voice; stored in memory so drafts sound like them |
| `intro-script` | Draft a round-tailored "tell me about yourself" (verbose for a screen, brief for a technical round…) in the user's own voice; needs profile + voiceprint |
| `humanize` | Strip AI-ness from any text (standalone, context-free); the skill form of the ghostwriter agent so it works on every surface |

## Agents (global)

| Agent | Role |
|-------|------|
| `ghostwriter` | Rewrites content to read as authentically the person's own voice; strips AI tells while preserving every fact/metric/keyword |
| `typesetter` | Renders a humanized profile → compiled `.tex`/`.pdf` via a skill template; runs the page/overfull verify loop |
| `ats-reviewer` | Scores ATS parseability + keyword/role match (rubric synthesized from the top open-source ATS checkers); returns a 0–100 scorecard and prioritized fixes |
| `panelist` | Reviews a document from ONE hiring persona (recruiter / hiring manager / tech lead / CTO…); returns Score, Good, Bad, Suggestions |

## Honesty stance

Across skills: **the user decides what to claim.** The agent does not police or refuse —
it warns about interview risk when evidence is thin, keeps the document self-consistent,
and labels estimates vs. hard numbers. For technical roles, repo git-history may show
code was primarily written by someone else; the agent surfaces that plainly and asks
about the user's actual involvement, then honors the user's framing decision.

## Adding a new skill

1. `mkdir skills/<skill-name>` (+ a `templates/` subdir if it renders documents).
2. Create `skills/<skill-name>/SKILL.md` with `name` + `description` frontmatter.
3. Reuse the global agents (`ghostwriter`, `typesetter`) in its pipeline.

## Adding a new agent

1. Create `agents/<agent-name>.md` with `name`, `description`, `tools` frontmatter.
2. Give it a catchy, self-explanatory name; keep it global so any skill can reuse it.

## License

[MIT](LICENSE). The default resume template is adapted from Jake Gutierrez's MIT-licensed
"Jake's Resume" (based on sb2nov's template); attribution is retained in the template and
the LICENSE file.
