---
name: hiring-panel-reviewer
description: Review a resume or cover letter from a panel of hiring personas derived from the candidate's target role (e.g. SSE → Technical Recruiter, Hiring Manager, Tech Lead, CTO), each returning a Score / Good / Bad / Suggestions report. Use when the user wants a multi-perspective critique of their document, mock-panel feedback, or to know how different interviewers would react. Then offers to implement suggestions — one at a time, grilling the user and routing accepted changes into the optimize flow (resume-optimizer or cover-letter-optimizer).
---

# Hiring Panel

Convene a panel of hiring personas to review the user's document, then help them act on
the feedback. **This skill is self-contained:** the per-persona report spec is bundled at
[references/panelist.md](references/panelist.md), so you write each report yourself — no
external agent is required. (In Claude Code you *may* spawn `panelist` agents in parallel to
produce the reports faster; the bundled spec is authoritative and identical.)

## Pipeline overview

```
Phase A: intake the document (resume or cover letter) + optional JD/company
Phase B: extract the target role & seniority
Phase C: derive the reviewer panel from the role (one-to-many)
Phase D: write one report per persona (per references/panelist.md) → Score/Good/Bad/Suggestions
Phase E: present the reports (per persona + a quick aggregate)
Phase F: implement loop — Yes/No overall, then Yes/No per suggestion;
         for each accepted suggestion, grill the user, then trigger the optimize flow
```

## Phase A — Intake

- **Document** — resume or cover letter, as a file (PDF/DOCX/`.tex`/text) or pasted text;
  prefer the compiled PDF. Detect which type it is (drives Phase F routing). If it's a
  career-forge output, you may also load the profile for context.
- **JD / company** *(optional)* — makes the personas concrete and targeted. Text or URL.

## Phase B — Extract the target role

Detect the target role and seniority from the document (title line, content, profile). If
ambiguous, ask the user (role, level, function). This drives the whole panel.

## Phase C — Derive the reviewer panel (one-to-many)

Build the panel **at runtime** from the role — do not use a fixed list. Assemble the
people who would actually decide on this candidate, typically 3–5:
- the **screener** who filters the function (recruiter/talent specialist),
- the **hiring manager** the role reports to,
- a **practitioner one–two levels up** (tech lead / senior IC / lead analyst),
- an **executive** in the reporting chain when the level warrants it (CTO / VP / Director).

Examples of the *pattern* (derive equivalents for the real role):
- **Senior Software Engineer** → Technical Recruiter · Engineering Manager · Tech Lead · CTO
- **Senior HR Business Partner** → HR Recruiter · HR Director · VP People
- **Data Analyst** → Analytics Recruiter · Head of Analytics · Lead Data Analyst
- **Enterprise AE (Sales)** → Sales Recruiter · Sales Manager · VP Sales

Briefly show the user the panel you assembled before running it.

## Phase D — Write one report per persona

For each persona, write a report following [references/panelist.md](references/panelist.md):
in that persona's voice and to their bar, produce **Score /10 + verdict, Good, Bad,
Suggestions**, citing specific lines/sections. The personas are independent — their
disagreement is the value.

**Optional speed-up (Claude Code):** because the reports are independent, you may spawn one
`panelist` agent per persona **in parallel** (issue all the calls in a single message) and
barrier on the results. Elsewhere, just write them yourself in sequence. Same output either
way; parallelism only cuts wall-clock, not token cost — so keep the panel bounded (below).

### Keep it bounded
- **Per persona, use only the document + JD + persona spec** — not the whole career profile,
  recruiter brief, or memory. Each reviews the document in front of it, not a life story.
- **Default panel size 3–4** (screener · hiring manager · practitioner one level up, plus an
  exec only when the level warrants). Don't inflate the panel.
- **Quick mode:** for a fast read, do a **single** most-relevant persona (usually the hiring
  manager); offer to expand afterward.

## Phase E — Present the reports

Show each persona's report in full. Add a short aggregate: the score spread, the concerns
that showed up across multiple personas (weight these highest), and any where personas
disagreed (a recruiter loves what a CTO flags, etc.).

## Phase F — Implement loop (offer, then per-suggestion, then optimize)

1. Prompt overall: **"Want to implement any of these suggestions? (Yes / No)"**
   - **No** → stop; the reports stand on their own.
2. On **Yes**, collect the suggestions across personas (de-duplicate overlapping ones).
   Go through them **one at a time**: **"Apply this one? (Yes / No)"**
3. For each **Yes**:
   - **Grill the user** to get the real substance behind the change — the missing metric,
     the depth of a claimed skill, the specifics of an achievement. Apply the **honesty
     stance**: if the suggestion asserts experience the user can't back, warn about the
     interview risk and let them decide; never fabricate.
   - **Route the confirmed change** by document type **and** whether a target exists:
     - a **JD/target company is in play** → the optimize flow
       (`resume-optimizer` for a resume, `cover-letter-optimizer` for a cover letter).
     - **no JD/target** (a pure quality pass) → the architect flow
       (`resume-architect` / `cover-letter-architect`), which folds the confirmed changes
       into the profile and re-renders. This matches the optimize skills' own rule:
       optimizing needs a target; without one, the architect owns the render.
   Batch the accepted-and-grilled changes into one pass so the document is re-humanized,
   re-rendered, and re-scored once, not per edit.
4. Offer to re-convene the panel on the revised document to confirm the scores moved.

> A panel score is judgment, not truth. Keep the honesty stance ahead of chasing a higher
> number — a suggestion the user can't defend in the room is not an improvement.
