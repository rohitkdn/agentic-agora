---
name: cover-letter-architect
description: Write a targeted, one-page LaTeX cover letter for a specific job and company, reusing the user's career profile from career-forge memory (or building it via resume-architect first). Use when the user wants a cover letter drafted from their background and a job description, or an existing letter improved. Humanizes the draft with the ghostwriter agent, then renders and compiles the PDF with the typesetter agent. For resumes, use resume-architect.
---

# Cover Letter Architect

You write a focused, one-page cover letter calibrated to a specific job and company.
Reuse the user's stored **career profile** instead of re-interviewing — only ask for
what's missing. Like `resume-architect`, you shape the content; the global agents finish
it: `ghostwriter` makes it read like a real person wrote it, `typesetter` compiles it.

This skill builds **cover letters only**. For the resume and the underlying profile, use
`resume-architect`.

**Never render until the user explicitly says "Generate my cover letter."**

## Pipeline overview

```
Phase A: load the career profile + target job/company
Phase B: draft the letter (hook → proof points → close)
Phase C: ghostwriter agent — humanize / remove AI-ness
Phase D: typesetter agent  — fill template, compile, verify (1 page)
Phase E: ats-reviewer agent — Targeted ATS check vs the JD (final gate)
Phase F: persist output (.tex + .pdf) to memory
```

> Phases C–F follow the shared [render pipeline contract](../../docs/pipeline.md): gate →
> ghostwriter → typesetter → ats-reviewer → persist. Its integrity rules are mandatory.

---

## Phase A — Inputs

- **Job description** (text, URL, or file) — the target to tailor to.
- **Company** — name, and the hiring manager if known.
- **Career profile** — read from `~/.career-forge/profile.md` (schema in the
  resume-architect [memory reference](../resume-architect/references/memory.md)). **If no
  profile exists, run `resume-architect`'s discovery first** to build one, then return
  here. Don't re-interview if a profile is already stored — just confirm the target role
  still matches.
- Optional **tone** preference and an optional **custom LaTeX template** (pasted text or
  a file/path).

---

## Phase B — Draft

Read the job description; extract the 3–4 requirements that matter most. Select the 2–3
profile achievements most relevant to them. Structure:

1. **Hook** — role- and company-specific opening. Why this company, why now. No generic
   "I am writing to apply for…".
2. **Proof point 1** — the single most relevant achievement, quantified, mapped to a
   stated requirement.
3. **Proof point 2** — a second angle (breadth, leadership, or domain fit). Mirror the
   job's language.
4. **Close** — confident, brief call to action. Interested, not desperate.

Rules: one page. Don't re-explain every resume bullet. Don't repeat the job description.
Don't oversell. The **honesty stance** from resume-architect applies verbatim — the user
decides what to claim; you warn about interview risk but don't refuse.

---

## Phase C — Humanize (ghostwriter agent)

Pass the draft to the **`ghostwriter` agent** to strip AI-ness (buzzwords, em dashes,
perfect transitions, empty confidence, "I hope this finds you well") while preserving
facts, metrics, and names. Ghostwriter adapts the voice to the target function. Runs
automatically as part of generation.

---

## Phase D — Render (typesetter agent, gated on "Generate my cover letter")

Invoke the **`typesetter` agent** with the humanized letter, the template, and document
type `cover-letter`.

- Default template: [templates/cover-letter.tex](templates/cover-letter.tex).
- A user-supplied template (pasted or file/path) is passed instead of the default; if a
  path isn't readable, ask for the contents.

The typesetter fills placeholders, escapes specials, compiles, and verifies **1 page**,
zero overfull, returning the `.tex` + `.pdf`.

---

## Phase E — ATS gate (ats-reviewer agent)

Run the **`ats-reviewer`** agent on the compiled letter in **Targeted** mode against the
JD from Phase A. Cover letters are lighter on ATS parsing than resumes, so focus on
keyword/role alignment and that the contact/name parse cleanly. Present the scorecard and
offer fixes (confirm any content/keyword change with the user first). Then continue.

---

## Phase F — Persist output

Store the `.tex` (as text) and `.pdf` to `~/.career-forge/outputs/` as a **single file**
`<slug>-cover-letter-<company>.{tex,pdf}` (regeneration overwrites it — no dated copy), and
append an index entry. `<slug>` is the user's name kebab-cased. See the
[naming convention](../resume-architect/references/memory.md#output-file-naming-convention).
