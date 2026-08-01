---
description: Answer questions you've been asked — application forms, screening questionnaires, HR forms — from your saved profile and recruiter brief (career-forge).
argument-hint: "[paste the questions, or a file/screenshot of them · + company/role if you have one]"
---

Invoke the **question-answerer** skill to draft answers to the questions the user was
asked. These are **answers keyed to questions**, not a message — no greeting, no sign-off.
If the input is really a message/thread to reply to, hand off to `message-composer`
instead; if it's a spoken "tell me about yourself", hand off to `intro-script`.

User-provided input (may be empty): $ARGUMENTS

Follow the skill's pipeline:
1. Capture the questions **verbatim** and number them; read the count back so none is
   dropped. Note the company/role, the surface they go onto (application form · email
   questionnaire · HR portal · take-home · follow-up), and any word/character limits. If no
   questions were given, ask for them.
2. Load career-forge memory: `profile.md` + `recruiter-brief.md` (and `voiceprint.md` if it
   exists, so the answers sound like the user). No profile → offer `resume-architect`, but
   don't block; source from the user instead.
3. Classify each question and mark coverage — **Covered** (memory answers it) · **Partial**
   (one detail missing) · **Needs you** (nothing in memory). Ask for all Partial/Needs-you
   items in **one batch**. Never invent.
4. Gate the sensitive ones: exact compensation and reason-for-leaving only with the user's
   explicit go-ahead; compliance questions (work auth, notice, non-compete, background)
   answered only from what the user stated; voluntary EEO/self-identification questions are
   **not** answered on their behalf.
5. Draft one answer per question — question answered in the first sentence, one concrete
   proof point, within the stated limit, honesty stance applied.
6. Run every answer through `ghostwriter` to humanize, then re-check word counts.
7. Respond with the structured output: **Coverage table** → **per-question answers** (each
   with source, word count, and any note) → **Open items** → **Before you submit** flags.
   Offer to append any genuinely new fact to `profile.md` (Yes/No, additive only).
   **Drafts only — nothing is submitted.**
