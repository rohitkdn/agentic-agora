---
description: Review a resume or cover letter from a role-derived hiring panel (recruiter, hiring manager, tech lead, CTO…) with Score/Good/Bad/Suggestions (career-forge).
argument-hint: "[resume or cover-letter file/text] [+ job description, optional]"
---

Invoke the **hiring-panel-reviewer** skill to review the user's document from multiple hiring
perspectives.

User-provided input (may be empty): $ARGUMENTS

Follow the skill's pipeline:
1. Intake the document (resume or cover letter — file or text; prefer the compiled PDF)
   and detect its type. Take the JD/company too if given.
2. Extract the target role and seniority.
3. Derive the reviewer panel at runtime from the role (one-to-many, e.g. SSE → Technical
   Recruiter · Engineering Manager · Tech Lead · CTO); show the panel to the user.
4. Run one `panelist` agent per persona, **in parallel** (independent — issue the calls in a
   single message where the host supports it; sequential fallback otherwise) → each returns
   Score /10, Good, Bad, Suggestions.
5. Present every report plus a short aggregate (shared concerns, disagreements).
6. Offer the implement loop: Yes/No overall, then Yes/No per suggestion. For each
   accepted suggestion, grill the user for the real substance (honesty stance — warn about
   interview risk, never fabricate), then route the change into the optimize flow
   (`resume-optimizer` for a resume, `cover-letter-optimizer` for a cover letter). Offer to
   re-convene the panel afterward.
