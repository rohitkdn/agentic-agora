---
name: cover-letter-optimizer
description: Tailor an existing cover letter to a specific job description or company — sharpen the why-this-company/why-this-role/why-now, map proof points to the JD's priorities, and surface gaps. Use when the user has a cover letter (or a stored profile) and a target JD and wants it optimized. Runs a gap/emphasis analysis, grills the user on weak spots, produces a company-specific variant WITHOUT changing the base profile, then humanizes (ghostwriter), renders (typesetter), and ATS-checks (ats-reviewer). The cover-letter counterpart to resume-optimizer.
---

# Optimize Cover Letter

Tailor a cover letter to one specific job. Start from the existing letter or the saved
career profile, find where it does and doesn't land against the target JD, fill the gaps
by asking the user, and produce a **company-specific variant**. The base profile stays
canonical and untouched — same rules as `resume-optimizer`.

**Never render until the user approves the tailored draft.**

## Pipeline overview

```
Phase A: intake the JD (text or URL) + company + the existing letter (or profile)
Phase B: load the base profile      (if none → cover-letter-architect / resume-architect first)
Phase C: gap/emphasis analysis      (JD priorities  vs.  the letter)
Phase D: grill the user on the gaps  (one at a time, honesty stance)
Phase E: build the tailored variant  (NOT written over the base profile)
Phase F: prompt Yes/No — add newly discovered context to memory (additive only)
Phase G: ghostwriter (humanize)  → typesetter (render letter, verify 1 page)
Phase H: ats-reviewer — Targeted ATS check vs the JD (final gate; fix loop)
Phase I: persist the tailored output to memory
```

> Phases G–I follow the shared [render pipeline contract](../../docs/pipeline.md): gate →
> ghostwriter → typesetter → ats-reviewer → persist. Its integrity rules are mandatory.

## Phase A — Intake

- **JD** — pasted text or a URL (fetch with WebFetch; if gated, ask the user to paste it).
- **Company** and hiring manager if known.
- **Existing letter** — file/text if the user has one; otherwise work from the profile.

### Guard — no JD and no target company → redirect to cover-letter-architect

Optimization tailors *toward a target*. If the user has provided **neither a job
description nor a target company** (and can't supply one when asked once), there's nothing
to tailor toward — **redirect to `cover-letter-architect`** instead, which writes the
letter from the profile. Tell the user plainly:

> Optimizing needs a job description or target company to tailor toward. Since there isn't
> one, I'll switch to **cover-letter-architect** to write your cover letter — you can run
> optimize later once you have a specific role in mind.

Then hand off to `cover-letter-architect` and stop this flow.

## Phase B — Load the base profile

Read `~/.career-forge/profile.md` (see the resume-architect
[memory reference](../resume-architect/references/memory.md)). If no profile and no
letter exist, run `cover-letter-architect` (or `resume-architect` for the profile) first,
then return.

## Phase C — Gap / emphasis analysis

Judge the letter against the JD, not by keyword count but by argument:
- Does it open with a hook specific to *this* company (why them, why now)?
- Do its proof points map to the JD's top 3–4 requirements?
- Does it mirror the JD's language without repeating the JD?
- Anything generic, off-target, overselling, or missing a required theme?

Classify each JD priority as **Addressed / Weak / Missing**.

## Phase D — Grill the user on the gaps

For each **Weak** or **Missing** priority, ask — one at a time — for the concrete proof
the letter needs (a specific achievement, a real reason for interest in this company, a
metric). Drill on vague answers. **Honesty stance:** if the user wants to claim
enthusiasm or experience they can't back, warn about the interview risk and let them
decide; never fabricate a reason-for-interest or an accomplishment.

## Phase E — Build the tailored variant

Rewrite toward this company: sharper hook, proof points reordered to the JD's priorities,
JD vocabulary mirrored, confirmed new points folded in. One page.

**This is a variant, not a rewrite of the base.** Never overwrite `profile.md` with the
JD-specific framing — that lives only in the generated output for this company.

## Phase F — Offer to update memory (always ask)

Prompt: **"Add the new things we uncovered to your saved profile? (Yes / No)"**
- **Yes** → **append** the newly discovered *facts* to `profile.md`, bump `updated`.
  **Additive only** — never modify existing base entries or write JD-specific framing back.
- **No** → leave `profile.md` untouched.

## Phase G — Humanize + render

On the user's go-ahead:
1. `ghostwriter` — remove AI-ness (buzzwords, em dashes, "I hope this finds you well").
2. `typesetter` — render with document type `cover-letter` and the cover-letter template
   ([../cover-letter-architect/templates/cover-letter.tex](../cover-letter-architect/templates/cover-letter.tex),
   or a user-supplied one); verify **1 page**, zero overfull.

## Phase H — ATS gate

Run `ats-reviewer` in **Targeted** mode against the JD — for a letter, focus on
keyword/role alignment and clean contact/name parsing. Present the scorecard; offer fixes
(confirm any content change with the user first).

## Phase I — Persist the tailored output

Store the `.tex` (as text) and `.pdf` under `~/.career-forge/outputs/` as a **single file**
`<slug>-cover-letter-<company>.{tex,pdf}` (regeneration overwrites it — no dated copy), and
append an index entry. Separate from the base profile. See the
[naming convention](../resume-architect/references/memory.md#output-file-naming-convention).
