---
description: Build a role-calibrated LaTeX resume of your chosen length, default 2 pages (career-forge).
argument-hint: "[existing resume path/text · repo path or zip · target role · or nothing]"
---

Invoke the **resume-architect** skill to build the user's resume.

User-provided input (may be empty): $ARGUMENTS

Follow the skill's pipeline:
1. Intake the input above. If it's empty, present the input menu and let the user pick
   (existing resume · start from scratch · repositories for technical roles).
2. Calibrate the target role and personas, then run the discovery interview.
3. After context-gathering, ask the user how many pages the resume should be (default 2),
   then assemble the career profile to fit that length and persist it to memory.
4. On the user's explicit "Generate my resume", run `ghostwriter` to humanize, then
   `typesetter` to compile and verify (the chosen page count), and persist the outputs.

Honor the honesty stance: the user decides what to claim; warn about interview risk, do
not refuse.
