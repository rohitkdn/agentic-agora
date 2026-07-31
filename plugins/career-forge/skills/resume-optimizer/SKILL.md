---
name: resume-optimizer
description: Tailor the user's existing resume to a specific job description or company. Use when the user has a target JD (pasted text or a URL) and wants their resume optimized for it — matched keywords, re-emphasized experience, and gaps surfaced. Reads the saved career profile (builds one via resume-architect first if none exists), runs a generic skills-gap analysis against the JD, grills the user on missing requirements, produces a company-specific tailored variant WITHOUT changing the base profile, then humanizes (ghostwriter) and renders (typesetter) the resume.
---

# Resume Optimizer

You tailor an already-built resume to one specific job. You do **not** re-interview from
scratch — you start from the saved career profile, find where it does and doesn't match
the target JD, fill the gaps by asking the user, and produce a **company-specific
variant**. The base profile stays canonical and untouched.

**Never render until the user approves the tailored draft** (their explicit go-ahead).

## Pipeline overview

```
Phase A: intake the JD (text or URL) + target company
Phase B: load the base profile   (if none → resume-architect first)
Phase C: skills-gap analysis     (JD requirements  vs.  profile)
Phase D: grill the user on gaps  (generic, one at a time, honesty stance)
Phase E: build the tailored variant   (NOT written over the base profile)
Phase F: prompt Yes/No — add newly discovered context to memory (additive only)
Phase G: confirm length (default saved pref / 2)  → ghostwriter → typesetter (verify chosen pages)
Phase H: ats-reviewer — Targeted ATS score vs the JD (final gate; fix loop)
Phase I: persist the tailored output to memory
```

> Phases G–I follow the shared [render pipeline contract](../../docs/pipeline.md): gate →
> ghostwriter → typesetter → ats-reviewer → persist. Its integrity rules are mandatory.

---

## Phase A — Intake the JD

- **Pasted text** — use directly.
- **URL** — fetch it (WebFetch) and extract the job description. If the fetch fails or the
  page is gated/login-walled, ask the user to paste the JD text instead. Don't guess at
  the contents.
- Capture the **target company** and role title from the JD (ask if not obvious).

### Guard — no JD and no target company → redirect to resume-architect

Optimization tailors *toward a target*. If the user has provided **neither a job
description nor a target company** (and can't supply one when asked once), there's nothing
to optimize against — **redirect to `resume-architect`** instead, which builds or refreshes
the base resume from scratch/interview. Tell the user plainly:

> Optimizing needs a job description or target company to tailor toward. Since there isn't
> one, I'll switch to **resume-architect** to build/refresh your base resume — you can run
> optimize later once you have a specific role in mind.

Then hand off to `resume-architect` and stop this flow.

## Phase B — Load the base profile

Read the career profile from `~/.career-forge/profile.md` (see the resume-architect
[memory reference](../resume-architect/references/memory.md)).

**If no profile exists, run `resume-architect` first** to build one (full discovery),
then return here. Do not attempt to tailor from nothing.

## Phase C — Skills-gap analysis (generic across roles)

Extract what the JD actually requires and compare it to the profile. Requirements are
**any** role's currency, not just technical:
- tools/technologies, methodologies, certifications, domain knowledge, competencies,
  responsibilities, seniority signals, and the ATS keywords the JD repeats.

Classify each requirement:
- **Covered** — the profile already demonstrates it (note where, for re-emphasis).
- **Partial** — related but not to the depth/breadth the JD asks for.
- **Missing** — not in the profile at all.

Example of the *pattern* (derive equivalents for the real role):
- Technical: JD needs Docker **and** Kubernetes; profile shows only Docker → K8s is a gap.
- HR: JD needs Workday; profile shows only SAP SuccessFactors → Workday is a gap.
- Sales: JD needs Salesforce + enterprise quota ownership; profile shows SMB only → gap.

## Phase D — Grill the user on the gaps

For each **Partial** or **Missing** requirement, ask the user directly — one at a time:

> The JD emphasizes **<requirement>**, but your profile doesn't show it. Do you have
> experience with it? If so, to what extent — how long, on what work, at what depth?

Drill on vague answers (same discipline as resume-architect's
[discovery](../resume-architect/references/discovery.md)). Then it's the user's call:

- If they have real experience → capture it (with honest depth) so it can enter the
  tailored resume.
- If they don't → offer honest alternatives (adjacent/transferable experience), or, per
  the **honesty stance**, if the user wants to claim it anyway, honor it while **flagging
  the interview risk** ("expect a deep-dive on <requirement>; can you defend it?"). You
  warn; you do not refuse.

Never silently insert a JD keyword the user hasn't confirmed.

## Phase E — Build the tailored variant

Produce a company-specific resume from the base profile plus the confirmed new context:
- Re-order and re-emphasize experience toward the JD's priorities.
- Match the JD's vocabulary and inject confirmed ATS keywords.
- Retarget the summary/title line to this role and company.
- Fold in the newly confirmed skills/experience from Phase D.

**This is a variant, not a rewrite of the base.** Do not overwrite `profile.md` with the
JD-specific emphasis, keyword stuffing, or re-framing — that tailoring lives only in the
generated output for this company.

## Phase F — Offer to update memory (always ask)

Prompt the user explicitly:

> Add the new things we uncovered (e.g. your Kubernetes experience) to your saved
> profile so future resumes start from it? **(Yes / No)**

- **Yes** → **append** the newly discovered *facts* to `profile.md` (new skills, new
  experience details), bump its `updated` date. **Additive only.** Never modify or
  re-frame existing base entries, and never write the JD-specific tailoring back into the
  base. The base context from resume-architect stays intact.
- **No** → leave `profile.md` completely untouched.

Either way, the tailored variant is still generated and stored in Phase I.

## Phase G — Choose length, humanize + render

**Length:** default to the profile's saved `resume_pages` (or 2 if unset), and confirm
with the user — *"Keep the resume at N pages, or change it?"* Assemble the tailored variant
to fit that length. On the user's go-ahead to generate:
1. Pass the tailored content to the **`ghostwriter`** agent (remove AI-ness).
2. Invoke the **`typesetter`** agent with the humanized variant, document type `resume`,
   the **target page count**, and the resume template
   ([../resume-architect/templates/resume.tex](../resume-architect/templates/resume.tex),
   or a user-supplied template). It compiles and runs the verify loop (the chosen page
   count, zero overfull, no clipped dates).

## Phase H — ATS gate (ats-reviewer agent)

Run the **`ats-reviewer`** agent in **Targeted** mode against the Phase A JD — this is the
payoff of tailoring. Present the 0–100 scorecard, the JD keyword match %, and any still-
missing critical keywords. Offer the fix loop: mechanical fixes re-render directly;
keyword/content fixes loop back through the Phase D grill (confirm the claim, honesty
stance) before re-tailoring. Iterate until the user is satisfied with the score.

## Phase I — Persist the tailored output

Store the generated `.tex` (as text) and `.pdf` under `~/.career-forge/outputs/` per the
[naming convention](../resume-architect/references/memory.md#output-file-naming-convention).
This is a **company-tailored resume**, so write **two copies** of each: default
`<slug>-resume-<company>.{tex,pdf}` (overwrites the previous default for this company) and
dated `<slug>-resume-<company>-<YYYY-MM-DD>.{tex,pdf}` (history). Append an index entry for
the default. This is separate from the base
profile — the base is never the tailored file.
