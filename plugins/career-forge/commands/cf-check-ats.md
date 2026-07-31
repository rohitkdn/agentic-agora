---
description: Score a resume or cover letter for ATS compatibility (optionally vs a job description) and apply fixes (career-forge).
argument-hint: "[document file/text] [+ job description text/url, optional]"
---

Invoke the **ats-review** skill to check the user's document against automated screening.

User-provided input (may be empty): $ARGUMENTS

Follow the skill's pipeline:
1. Intake the document (resume or cover letter — a file or pasted text; prefer the
   compiled PDF). Intake the job description too if given (text or URL; fetch the URL, and
   if gated, ask the user to paste it). No career-forge profile is required.
2. Run the `ats-reviewer` agent — Targeted (with a JD) or General (without) — to parse the
   document as an ATS would, score the five dimensions, and produce the composite 0–100,
   verdict, missing critical keywords, and prioritized fixes.
3. Present the scorecard and fix list.
4. Offer the fix → re-score loop. Apply mechanical/formatting fixes directly and
   re-render; for content/keyword fixes, confirm the claim with the user first (honesty
   stance — warn about interview risk, never insert an unconfirmed keyword).
