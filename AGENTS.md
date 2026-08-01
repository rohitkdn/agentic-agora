# rohitkdn-agentic-agora — multi-harness agentic plugin marketplace

A portable marketplace of agentic plugins, authored once as Markdown and consumable across
six AI coding harnesses (Claude Code, Codex CLI, Cursor, OpenCode, Gemini CLI, GitHub
Copilot). **Current plugins:** [`career-forge`](plugins/career-forge) — a job-hunt toolkit
(resumes, cover letters, ATS scoring, hiring-panel review, recruiter replies, application
answers, voiceprint, interview intros).

**This file is the canonical context file.** Codex CLI, OpenCode, Cursor, and GitHub
Copilot read it directly. Claude Code reads it via `CLAUDE.md` (a symlink to this file) and
installs plugins natively from `.claude-plugin/marketplace.json`. Gemini CLI reads it via
`gemini-extension.json` (`contextFileName`) / `.gemini/settings.json`. `GEMINI.md` is also a
symlink to this file.

> Read this like a table of contents. Per-plugin detail lives in each plugin's `README.md`
> and `workflows.md`.

## How each harness consumes this marketplace

| Harness | Install / entry point |
|---------|-----------------------|
| **Claude Code** | `/plugin marketplace add <this-repo>`, then install a plugin (e.g. `career-forge`). Manifest: `.claude-plugin/marketplace.json`. |
| **OpenAI Codex CLI** | Reads `AGENTS.md`. Registry: `.agents/plugins/marketplace.json`. |
| **Cursor** | Reads `AGENTS.md` + `.cursor/rules/*.mdc`. Marketplace: `.cursor-plugin/marketplace.json`. |
| **OpenCode** | Reads `AGENTS.md` directly (native support). |
| **Gemini CLI** | Extension manifest `gemini-extension.json` → `contextFileName: AGENTS.md`; `.gemini/settings.json`. |
| **GitHub Copilot** | Reads `AGENTS.md` and `.github/copilot-instructions.md` (symlink to it). |

On harnesses without native slash-commands, invoke a capability by **describing the intent**
(e.g. "build my resume") — the model follows the matching skill's `SKILL.md`. The commands
below are namespaced `<plugin-slug>:<command>` (e.g. `career-forge:cf-build-resume`).

---

# Plugin: career-forge

Job-hunt skills with global agents. Full docs: [README](plugins/career-forge/README.md) ·
[workflows + diagrams](plugins/career-forge/workflows.md).

## Skills (capabilities)

Each is a folder under `plugins/career-forge/skills/<name>/SKILL.md`. To use one, follow its
`SKILL.md`.

| Skill | Does | Command |
|-------|------|---------|
| [resume-architect](plugins/career-forge/skills/resume-architect/SKILL.md) | Interview → role-calibrated LaTeX resume (chosen length, default 2pp) | `career-forge:cf-build-resume` |
| [cover-letter-architect](plugins/career-forge/skills/cover-letter-architect/SKILL.md) | One-page cover letter from the stored profile | `career-forge:cf-write-cover-letter` |
| [resume-optimizer](plugins/career-forge/skills/resume-optimizer/SKILL.md) | Tailor the saved resume to a JD (no JD → resume-architect) | `career-forge:cf-optimize-resume` |
| [cover-letter-optimizer](plugins/career-forge/skills/cover-letter-optimizer/SKILL.md) | Tailor a cover letter to a JD (no JD → cover-letter-architect) | `career-forge:cf-optimize-cover-letter` |
| [ats-review](plugins/career-forge/skills/ats-review/SKILL.md) | Score any doc for ATS compatibility + fix loop | `career-forge:cf-check-ats` |
| [hiring-panel-reviewer](plugins/career-forge/skills/hiring-panel-reviewer/SKILL.md) | Multi-persona review (Score/Good/Bad/Suggestions) + implement loop | `career-forge:cf-hiring-panel-review` |
| [recruiter-brief](plugins/career-forge/skills/recruiter-brief/SKILL.md) | Persist notice/comp/preferences for recruiter replies | `career-forge:cf-save-brief` |
| [message-composer](plugins/career-forge/skills/message-composer/SKILL.md) | Draft emails / LinkedIn / WhatsApp (reply or new) | `career-forge:cf-compose-message` |
| [question-answerer](plugins/career-forge/skills/question-answerer/SKILL.md) | Answer shared questions (application forms, questionnaires) from profile + brief | `career-forge:cf-answer` |
| [voiceprint](plugins/career-forge/skills/voiceprint/SKILL.md) | Profile the user's communication style → memory | `career-forge:cf-capture-voice` |
| [intro-script](plugins/career-forge/skills/intro-script/SKILL.md) | Round-tailored "tell me about yourself" in the user's voice | `career-forge:cf-write-intro` |
| [humanize](plugins/career-forge/skills/humanize/SKILL.md) | Strip AI-ness from any text (standalone; same ruleset as the ghostwriter agent) | `career-forge:cf-humanize` |

## Agents (global, reusable)

Subagents under `plugins/career-forge/agents/<name>.md`. They're **Claude-Code
accelerators** (subagent isolation / parallelism), not hard dependencies: `ats-review` and
`hiring-panel-reviewer` bundle their logic in-skill (`references/rubric.md`, `references/panelist.md`)
and run anywhere. `ghostwriter`/`typesetter` power the LaTeX render pipeline, which only runs
in Claude Code (it needs `pdflatex`); the standalone `humanize` skill covers de-AI-ing text
everywhere else.

| Agent | Role |
|-------|------|
| [ghostwriter](plugins/career-forge/agents/ghostwriter.md) | Strips AI-ness; rewrites in the user's/function's authentic voice |
| [typesetter](plugins/career-forge/agents/typesetter.md) | Fills a LaTeX template, compiles, verifies (page count / overfull) |
| [ats-reviewer](plugins/career-forge/agents/ats-reviewer.md) | ATS parse + keyword/role scoring; prioritized fixes |
| [panelist](plugins/career-forge/agents/panelist.md) | One hiring persona's review report |

## Memory store

Persists to `~/.career-forge/` (fallback `./career-forge-data/`): `profile.md`,
`recruiter-brief.md` (sensitive), `voiceprint.md`, and `outputs/`. See the
[memory reference](plugins/career-forge/skills/resume-architect/references/memory.md).

## Cross-cutting rules

- **Honesty stance** — the user decides what to claim; warn about interview risk and label
  estimates, but never fabricate or refuse.
- **Render gate** — nothing compiles until the user gives an explicit go-ahead.
- **Base profile is canonical** — optimize flows write tailored variants to `outputs/` and
  only ever *append* to `profile.md`, never rewrite it.
- **Drafts, not sends** — `message-composer` and `question-answerer` return drafts; nothing
  is ever sent or submitted.

The document skills share one render sequence — see the
[render pipeline contract](plugins/career-forge/docs/pipeline.md) (gate → ghostwriter →
typesetter → ats-reviewer → persist). It's instruction-enforced by design, not a hook, so it
ports across harnesses.

## Requirements

`pdflatex` (TeX) for the `typesetter`; `pdftotext`/`pdfinfo` (poppler) for the
`ats-reviewer`. Both degrade gracefully if absent.
