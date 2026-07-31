# Render pipeline contract

The shared, mandatory shape every document skill (`resume-architect`,
`cover-letter-architect`, `resume-optimizer`, `cover-letter-optimizer`) follows to turn
gathered content into a persisted document. It exists so the sequence doesn't drift between
skills.

```
gather content → assemble profile → [RENDER GATE] → ghostwriter → typesetter → ats-reviewer → persist
```

## Integrity rules (do not skip or reorder)

1. **Render gate first.** Nothing is compiled until the user gives an explicit go-ahead
   ("Generate my resume/cover letter", or approval of a tailored draft). No silent renders.
2. **Humanize before typeset.** The `typesetter` only ever receives content that has already
   passed through `ghostwriter`. Never render a raw, un-humanized draft.
3. **ATS gate before persist.** Run `ats-reviewer` on the compiled document and surface the
   scorecard before the files are stored.
4. **Honesty stance throughout.** The user decides what to claim; warn about interview risk,
   label estimates, never fabricate or refuse. See each skill's honesty-stance section.
5. **Base profile is canonical.** Optimize flows write tailored variants to `outputs/` and
   only ever *append* to `profile.md` (opt-in), never rewrite it.

## Why it's instruction-enforced (by design)

This ordering is enforced by the skill instructions, **not** by a runtime hook. That is a
deliberate portability choice: the plugin is plain Markdown that must work across Claude
Code, Codex CLI, Cursor, OpenCode, Gemini CLI, and Copilot. Runtime hooks are Claude-Code-
specific and, in any case, fire on tool events — they cannot enforce an internal
agent-to-agent sequence. Keeping the contract in one referenced doc (rather than duplicated
prose per skill) is how we keep the sequence consistent without a host-specific mechanism.

If a future deployment is Claude-Code-only and wants a hard guarantee, a `Stop`/`PreToolUse`
hook could *check* that a persist step wasn't reached without a prior humanize+render — but
that's an optional, non-portable add-on, not part of this contract.
