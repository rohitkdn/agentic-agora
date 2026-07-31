---
name: intro-script
description: Draft a spoken "tell me about yourself" introduction tailored to the target role and interview round — verbose and warm for a recruiter screen, brief and precise for a technical round, impact-focused for a hiring manager, and so on. Writes it in the user's own voice using their voiceprint, work history, and (optionally) recruiter brief from career-forge memory. Requires a resume profile and a voiceprint (both mandatory — triggers those skills first if missing); recruiter brief is optional.
---

# Intro Script

Draft the introduction the user will *say* at the start of an interview, calibrated to the
round and spoken in their own voice. You don't render anything — you return a script (plus
delivery notes).

Address the user in the **second person** throughout.

## Prerequisites (check first)

| Input | Required | If missing |
|-------|----------|-----------|
| Resume profile (`profile.md`) | **mandatory** | run `resume-architect` first, then return |
| Voiceprint (`voiceprint.md`) | **mandatory** | run `voiceprint` first, then return |
| Recruiter brief (`recruiter-brief.md`) | optional | proceed without; use it if present |

**Trigger the profiling step before drafting.** If no voiceprint exists, run the
`voiceprint` skill so the intro sounds like the user, not a template — then continue.

## Pipeline overview

```
Phase A: intake — target role + interview round (+ optional company/JD)
Phase B: ensure prerequisites (profile + voiceprint; recruiter-brief optional)
Phase C: draft the intro — round-calibrated verbosity, in the user's voice
Phase D: respond — script + delivery notes + a shorter/longer variant
```

## Phase A — Intake

Get the **target role** and the **interview round** (screening · technical · hiring
manager · behavioral · system design · executive · panel). If the round isn't given, ask —
it drives everything. Take the target company / JD too if the user has one.

## Phase B — Ensure prerequisites

- Load `~/.career-forge/profile.md` — the work history and achievements. If absent, run
  `resume-architect` first.
- Load `~/.career-forge/voiceprint.md` — the user's communication style. **If absent, run
  `voiceprint` first** (this is the profiling step; it must happen before drafting).
- Load `~/.career-forge/recruiter-brief.md` if present — for motivation ("why looking"),
  availability, and targets, used where the round calls for them.

## Phase C — Draft

Write the intro using the round guidance in [references/rounds.md](references/rounds.md):
- **Calibrate verbosity and focus to the round** — e.g. a screening intro is verbose and
  warm (arc, motivation, what you're looking for); a technical-round intro is brief yet
  precise (current focus + one depth signal, no career history).
- **Write in the user's voice** — match the voiceprint's tone, rhythm, vocabulary depth,
  and phrasing so it sounds natural when *they* say it. Avoid AI tells and em dashes
  (borrow the `ghostwriter` principles), but the voiceprint governs — don't flatten their
  personality into a generic "professional" voice.
- **Truthful** — honesty stance applies; pull facts from the profile and motivation/
  logistics from the recruiter brief. Don't invent. Ask the user for anything a strong
  intro needs that isn't in memory.

## Phase D — Respond

Return:
- the **intro script** (ready to say aloud),
- **delivery notes** — what to emphasize, natural pause points, rough duration,
- an optional **shorter or longer variant** for flexibility.

This is a spoken script for the user to practice and deliver — nothing is sent or rendered.
