---
description: Tailor your saved resume to a specific job description or company (career-forge).
argument-hint: "[job description text/url · company]"
---

Invoke the **resume-optimizer** skill to tailor the user's resume to a target job.

User-provided input (may be empty): $ARGUMENTS

Follow the skill's pipeline:
1. Intake the JD from the input above — pasted text, or fetch the URL (if the fetch fails
   or is gated, ask the user to paste it). Capture the target company. **If there's no JD
   and no target company, redirect to `resume-architect`** (nothing to optimize toward)
   and stop.
2. Load the base career profile from career-forge memory. If none exists, run
   `resume-architect` first to build one, then return here.
3. Run the skills-gap analysis (JD requirements vs. profile) and grill the user, one at a
   time, on Partial/Missing requirements — capturing honest depth. Honor the honesty
   stance: warn about interview risk, don't refuse.
4. Build the company-specific tailored variant WITHOUT overwriting the base profile.
5. Always ask Yes/No before adding any newly uncovered facts to memory (additive only;
   never change the base context).
6. On the user's go-ahead, run `ghostwriter` to humanize, then `typesetter` to render and
   verify (the chosen page count — default the saved preference or 2), and store the
   tailored output in memory.
