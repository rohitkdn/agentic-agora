# Trigger fixtures (eval seed)

Skills are auto-invoked by the model from their `description`. This is the seed eval for
that behavior: example user prompts and the skill that *should* trigger, plus negatives
that should trigger **nothing** in this plugin. Use it as a manual checklist now, and as the
fixture set if/when an automated triggering eval is wired up (run each prompt, assert the
expected skill is chosen).

> Status: seed / manual. Not yet automated — see the D1 finding in the review. Expand
> coverage (edge cases, near-miss phrasings) before claiming triggering accuracy.

## Positive fixtures (prompt → expected skill)

| # | User prompt | Expected skill |
|---|-------------|----------------|
| 1 | "Help me build a resume for a senior backend role." | `resume-architect` |
| 2 | "Turn my experience into a 2-page resume." | `resume-architect` |
| 3 | "Write a cover letter for this Stripe job." | `cover-letter-architect` |
| 4 | "Tailor my resume to this job description: …" | `resume-optimizer` |
| 5 | "Optimize my resume for this Google JD." | `resume-optimizer` |
| 6 | "Adapt my cover letter to this posting." | `cover-letter-optimizer` |
| 7 | "Will my resume pass ATS? Score it." | `ats-review` |
| 8 | "Check keyword match against this JD." | `ats-review` |
| 9 | "How would a hiring panel react to my resume?" | `hiring-panel-reviewer` |
| 10 | "Give me recruiter/hiring-manager feedback on this." | `hiring-panel-reviewer` |
| 11 | "Save my notice period and comp expectations." | `recruiter-brief` |
| 12 | "A recruiter emailed me — help me reply." | `message-composer` |
| 13 | "Draft a LinkedIn message to this recruiter." | `message-composer` |
| 14 | "Profile how I write so drafts sound like me." | `voiceprint` |
| 15 | "Write my 'tell me about yourself' for a screening call." | `intro-script` |
| 16 | "Make this bullet sound less AI-generated." | `humanize` |
| 17 | "This application form asks 5 questions — help me answer them." | `question-answerer` |
| 18 | "Answer 'why do you want to work here?' for Stripe, 150 words." | `question-answerer` |
| 19 | "The recruiter sent a screening questionnaire. Draft my answers." | `question-answerer` |

## Negative fixtures (should trigger NOTHING in this plugin)

| # | User prompt | Why |
|---|-------------|-----|
| N1 | "Refactor this Python function." | Unrelated to job-hunt documents. |
| N2 | "What's the weather today?" | Off-domain. |
| N3 | "Summarize this research paper." | Not a career document task. |
| N4 | "Fix the failing unit test." | Engineering task, not resume/interview. |

## What to watch for
- **Over-triggering:** generic writing/editing prompts (N-series) pulling in `ghostwriter`
  or `resume-architect`.
- **Under-triggering / confusion between siblings:** `resume-architect` vs `resume-optimizer`
  (build-from-scratch vs tailor-to-JD), and `cover-letter-architect` vs `cover-letter-optimizer`.
  The discriminator is whether a **specific JD/company** is present.
- **question-answerer vs message-composer:** both read profile + recruiter-brief. The
  discriminator is the **output shape** — a list of questions to answer into fields
  (`question-answerer`) vs a message to send with greeting/sign-off (`message-composer`).
  Fixture 19 is the near-miss: the questions arrived by email, but the deliverable is
  answers, not a reply. If the user wants the email written back, it's `message-composer`.
- **question-answerer vs intro-script:** written form answers vs a spoken intro script.
- **ats-review vs hiring-panel-reviewer:** ATS = automated/keyword screening; hiring-panel-reviewer = human
  persona judgment.
