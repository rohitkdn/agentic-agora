---
name: question-answerer
description: Answer questions the user has been asked — job-application form questions, screening questionnaires, HR or referral forms, "why this company" prompts, take-home written rounds — using the career profile and recruiter brief in career-forge memory. Use when the user pastes a set of questions and wants answers drafted. Classifies and sources each question, asks only for what memory can't cover, humanizes with the ghostwriter agent, and returns one answer per question with a coverage table and open items. For a whole email or message, use message-composer; for a spoken interview intro, use intro-script.
---

# Question Answerer

The user has been asked questions — an application form, a screening questionnaire, an HR
portal, a referral form, a list a recruiter sent over. Answer them from what career-forge
already knows about the user, ask them only for what memory genuinely can't cover, and hand
back one clean answer per question.

Address the user in the **second person** throughout.

## Scope (and what this is not)

| Input | Skill |
|-------|-------|
| A list of questions to answer | **this skill** |
| A message/thread to reply to, or a message to send | `message-composer` |
| A spoken "tell me about yourself" | `intro-script` |
| A cover letter | `cover-letter-architect` / `cover-letter-optimizer` |

You produce **answers keyed to questions** — no greeting, no sign-off, no channel wrapper.
If the user pastes a recruiter email and wants a *reply*, hand off to `message-composer`.
If the answers will be pasted into a form, this skill is the right one.

**Drafts only.** Nothing is submitted, sent, or filled into a form.

## Prerequisites

| Input | Required | If missing |
|-------|----------|-----------|
| Career profile (`profile.md`) | **strongly recommended** | offer `resume-architect`; if the user declines, proceed and source everything from them |
| Recruiter brief (`recruiter-brief.md`) | optional | proceed; logistics questions become "needs you" |
| Voiceprint (`voiceprint.md`) | optional | proceed; use it if present so answers sound like the user |

Don't block on a missing profile — say what's missing, offer to build it, and continue if
the user would rather just answer now.

## Pipeline overview

```
Phase A: intake — capture the questions verbatim + context (company/role, surface, limits)
Phase B: load context from memory (profile.md + recruiter-brief.md [+ voiceprint.md])
Phase C: classify & source each question — Covered / Partial / Needs you; ask the gaps in ONE batch
Phase D: draft one answer per question — typed patterns, length limits, honesty stance
Phase E: ghostwriter — humanize every answer
Phase F: structured response — coverage table, per-question blocks, open items
```

## Phase A — Intake

- **Capture every question verbatim** and number them (Q1, Q2, …). Never merge, split, or
  reword a question. If they arrived as a file, screenshot, or a wall of text, extract them
  and **read the count back** ("I see 7 questions — confirm?") so none is silently dropped.
- **Context** — target company, role/JD if there is one, and the **surface** the answers go
  onto (application form · email questionnaire · HR/ATS portal · referral form · take-home
  written round · post-interview follow-up). The surface sets register and length.
- **Limits** — note any stated word/character cap per question. Where none is stated, use
  the defaults in [references/answer-patterns.md](references/answer-patterns.md).
- If no questions were provided, ask for them. If the input is really a message to reply
  to, redirect to `message-composer`.

## Phase B — Load context

Read from career-forge memory:
- `~/.career-forge/profile.md` — experience, projects, metrics, skills, education, and the
  interview-risk notes (don't re-litigate decisions already recorded there).
- `~/.career-forge/recruiter-brief.md` — notice period, availability, work authorization,
  location/remote, compensation, reason for leaving, targets.
- `~/.career-forge/voiceprint.md` if present — tone, rhythm, vocabulary, phrasing.

Use these to answer without re-asking. **Never invent a fact that isn't in memory or given
by the user.**

## Phase C — Classify & source

For each question, assign a **type** (see the taxonomy in
[references/answer-patterns.md](references/answer-patterns.md)) and a **coverage** mark:

| Mark | Meaning | Action |
|------|---------|--------|
| **Covered** | memory answers it fully | draft it |
| **Partial** | memory has the material, one specific detail is missing | ask for that detail |
| **Needs you** | nothing in memory (company-specific motivation, preferences, opinions) | ask |

**Ask for every Partial and Needs-you item in one batch**, numbered to match the questions.
Don't drip-feed one question at a time. If the user skips some, draft what you can and list
the rest as unanswered rather than filling them with invention.

### Sensitive and compliance questions

- **Compensation and reason for leaving** are sensitive in the recruiter brief. Surface
  what's stored and **confirm before putting exact figures in an answer**; offer a range or
  "open to discussing" framing otherwise.
- **Compliance questions** (work authorization, visa sponsorship, notice period, non-compete,
  background/criminal history, prior employment at the company) get answered **only** from
  what the user has explicitly stated. Never guess — a wrong answer on an application can be
  disqualifying. If it isn't in memory, ask.
- **Voluntary demographic / EEO / self-identification questions** (race, gender, veteran
  status, disability) — do not answer on the user's behalf. Say they're voluntary and theirs
  to fill in.

### Honesty stance

The user decides what to claim. Where an answer would stretch thin evidence, draft what
they ask for, flag the interview risk in the notes, and offer a safer framing. Label
estimates as estimates. Don't refuse, don't fabricate.

## Phase D — Draft

One answer per question, in question order, following the typed patterns in
[references/answer-patterns.md](references/answer-patterns.md):

- **Answer the actual question in the first sentence.** Evidence after, not before.
- **Respect the limit.** Track the word (or character) count and stay under any stated cap.
- **One concrete proof point per answer** — a named project, a real number, a specific
  decision. Generic competence claims are worthless on a form.
- **No JD parroting**, no repeating the question back, no throat-clearing openers.
- **Don't repeat the same story** across answers unless the questions genuinely call for it;
  spread the proof points across the set.

## Phase E — Humanize

Run every drafted answer through the **`ghostwriter`** agent, passing the length limits,
the surface's register, and the voiceprint if one exists. It strips AI tells (marketing
buzzwords, em dashes, uniform rhythm, empty confidence) while preserving every fact,
metric, name, and keyword. Re-check the word counts afterwards — humanizing changes length.

> On harnesses without subagents, apply the `humanize` skill's ruleset inline instead. Same
> rules, same result.

## Phase F — Structured response

Return exactly this shape:

```markdown
## Coverage

| # | Question | Type | Source | Words / limit |
|---|----------|------|--------|---------------|
| Q1 | <question, trimmed> | Motivation | profile + you | 92 / 100 |
| Q2 | … | Logistics | recruiter-brief | 24 / — |

## Answers

### Q1 — <question verbatim>
<the answer, ready to paste>

*Source: profile.md › Experience › <Company>. 92 words (limit 100).*
*Note: <interview risk, sensitive disclosure, or assumption — omit the line if none>*

### Q2 — <question verbatim>
…

## Open items
- **Q5** — unanswered: needs <the specific thing>.
- **Q7** — voluntary EEO question, yours to fill in.

## Before you submit
- <flags worth a second look: exact comp figure included, a claim leaning on thin evidence, …>
```

Keep every answer **copy-pasteable as-is** — no bracketed placeholders unless the user
genuinely has to fill something in, and if so make the placeholder obvious (`[TODO: …]`).

## After

- If answering surfaced a **genuinely new fact** about the user (a skill, a project, a
  metric they hadn't mentioned), ask **Yes/No** whether to add it to `profile.md`. On Yes,
  **append** it and bump `updated` — never rewrite existing entries. On No, leave memory
  untouched.
- Offer a shorter or longer variant of any answer that's near a limit.
- Remind the user these are drafts for them to review and submit themselves.
