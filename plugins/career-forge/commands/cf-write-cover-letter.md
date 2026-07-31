---
description: Write a targeted one-page LaTeX cover letter from your stored profile (career-forge).
argument-hint: "[job description path/text/url · company · or nothing]"
---

Invoke the **cover-letter-architect** skill to write the user's cover letter.

User-provided input (may be empty): $ARGUMENTS

Follow the skill's pipeline:
1. Load the career profile from career-forge memory. If none exists, run
   `resume-architect`'s discovery first to build one, then return here.
2. Read the job description and company from the input above (ask for whatever is
   missing — the target job and company are required).
3. Draft the letter: company-specific hook, two proof points mapped to the job's top
   requirements, confident close. One page.
4. On the user's explicit "Generate my cover letter", run `ghostwriter` to humanize,
   then `typesetter` to compile and verify (1 page), and persist the outputs.

Honor the honesty stance: the user decides what to claim; warn about interview risk, do
not refuse.
