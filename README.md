# rohitkdn-agentic-agora

A **multi-harness agentic plugin marketplace** — plugins authored once as Markdown and
consumable across six AI coding harnesses (Claude Code, Codex CLI, Cursor, OpenCode, Gemini
CLI, GitHub Copilot). The canonical context file is [`AGENTS.md`](AGENTS.md).

## Plugins

| Plugin | What it does |
|--------|--------------|
| [career-forge](plugins/career-forge) | Job-hunt toolkit: build/tailor resumes & cover letters, ATS scoring, hiring-panel review, recruiter-brief, message drafting, application answers, voiceprint, and interview intro scripts. |

## Install (multi-harness)

Each harness has a native entry point; all read the same source of truth.

| Harness | How to install / use |
|---------|----------------------|
| **Claude Code** | `/plugin marketplace add <this-repo>`, then install `career-forge`. Manifest: `.claude-plugin/marketplace.json`. |
| **OpenAI Codex CLI** | Reads `AGENTS.md`. Registry: `.agents/plugins/marketplace.json`. |
| **Cursor** | Reads `AGENTS.md` + `.cursor/rules/`. Marketplace: `.cursor-plugin/marketplace.json`. |
| **OpenCode** | Reads `AGENTS.md` directly. |
| **Gemini CLI** | `gemini-extension.json` (`contextFileName: AGENTS.md`) + `.gemini/settings.json`. |
| **GitHub Copilot** | `AGENTS.md` + `.github/copilot-instructions.md`. |

`CLAUDE.md`, `GEMINI.md`, and `.github/copilot-instructions.md` are symlinks to `AGENTS.md`
so every harness reads one source of truth.

> **Compatibility note.** `AGENTS.md` (the shared context file) is the reliable, verified
> path — it's read directly by Codex CLI, OpenCode, Cursor, and Copilot, and by Gemini via
> `contextFileName`. The per-harness *marketplace* manifests (`.agents/plugins/`,
> `.cursor-plugin/`) follow the format of the reference marketplace and may need a tweak for
> your tool's current version; validate them against your harness's docs before relying on
> one-click marketplace install. Claude Code's `.claude-plugin/marketplace.json` is validated
> (`claude plugin validate`).

## Layout

```
agentic-agora/
├── AGENTS.md                       # canonical context hub (all harnesses)
├── CLAUDE.md · GEMINI.md           # symlinks → AGENTS.md
├── gemini-extension.json           # Gemini CLI extension manifest
├── .claude-plugin/marketplace.json # Claude Code marketplace
├── .agents/plugins/marketplace.json# Codex CLI registry
├── .cursor-plugin/marketplace.json # Cursor marketplace
├── .cursor/rules/career-forge.mdc  # Cursor rule
├── .gemini/settings.json           # Gemini settings
├── .github/copilot-instructions.md # symlink → AGENTS.md (Copilot)
└── plugins/
    └── career-forge/               # the plugin (skills, agents, commands, docs)
```

## Adding a plugin

1. Create `plugins/<name>/` with its own `.claude-plugin/plugin.json`, `skills/`,
   `agents/`, `commands/`.
2. Add an entry (source `./plugins/<name>`) to each marketplace manifest.
3. Index its capabilities in `AGENTS.md`.

## Validation

Structural invariants (JSON validity, skill/agent/command frontmatter, relative-link
resolution, marketplace `source` existence, symlink resolution, mermaid fence balance, and a
no-`cf-` regression guard) are checked by a dependency-free script, run in CI on every push:

```bash
python tools/validate.py
```

For Claude Code specifically, also run `claude plugin validate ./plugins/career-forge --strict`.

Skill **triggering** quality (which skill auto-activates for a given prompt) has a seed
fixture set at [`plugins/career-forge/evals/trigger-fixtures.md`](plugins/career-forge/evals/trigger-fixtures.md) —
currently a manual checklist, not yet automated.

## License

[MIT](LICENSE).
