---
description: Tailor your cover letter to a specific job description or company (career-forge).
argument-hint: "[job description text/url · company]"
---

Invoke the **cover-letter-optimizer** skill to tailor the user's cover letter to a target
job.

User-provided input (may be empty): $ARGUMENTS

Follow the skill's pipeline:
1. Intake the JD from the input above — pasted text, or fetch the URL (if gated, ask the
   user to paste it). Capture the company and the existing letter if the user has one.
   **If there's no JD and no target company, redirect to `cover-letter-architect`**
   (nothing to tailor toward) and stop.
2. Load the base career profile from career-forge memory. If none (and no letter) exists,
   run `cover-letter-architect` / `resume-architect` first, then return.
3. Run the gap/emphasis analysis (why-this-company, proof points vs the JD's priorities)
   and grill the user, one at a time, on Weak/Missing priorities. Honor the honesty stance.
4. Build the company-specific tailored variant WITHOUT overwriting the base profile.
5. Always ask Yes/No before adding any newly uncovered facts to memory (additive only).
6. On the user's go-ahead, run `ghostwriter` → `typesetter` (1 page) → `ats-reviewer`
   (Targeted), then store the tailored output in memory.
