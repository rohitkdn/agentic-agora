---
name: message-composer
description: Draft an email or a LinkedIn/WhatsApp message — either a reply to something the user received (recruiter outreach, follow-up, intro) or a new message from the user's context. Pulls facts from the resume profile and recruiter brief in career-forge memory, follows channel-specific guidelines, replies with exactly what the thread asks (nothing more or less), reviews new messages for anything missing, humanizes with the ghostwriter agent, and returns the draft for the user to send. Drafts only — never sends.
---

# Message Composer

Draft a professional email or message and hand it back for the user to send. Two modes:
**Reply** (respond to something received) and **New** (compose from the user's context).
Full rules live in [references/guidelines.md](references/guidelines.md).

**This skill drafts only. It never sends** — sending is the user's action.

## Pipeline overview

```
Phase A: intake — the received message (Reply) or the goal/context (New) + channel
Phase B: load context from memory (profile.md + recruiter-brief.md)
Phase C: draft
         · Reply → answer exactly what's asked, nothing more/less
         · New   → draft from context, then review for anything missing
Phase D: ghostwriter — humanize for the channel
Phase E: present the draft (+ any review notes) for the user to send
```

## Phase A — Intake & classify

- **Mode** — did the user paste a **message/thread to reply to** (Reply), or describe a
  **new message they want to send** (New)? If unclear, ask.
- **Channel** — email · LinkedIn · WhatsApp. Infer from the input (a pasted email → email;
  a short DM → LinkedIn/WhatsApp) or ask. Channel sets length, format, and tone (see
  guidelines).

## Phase B — Load context

Read from career-forge memory:
- `~/.career-forge/profile.md` — background, roles, achievements.
- `~/.career-forge/recruiter-brief.md` — notice period, availability, work auth, comp,
  targets, etc.

Use these to answer factual questions without re-asking. If the message needs a fact
that's in neither, **ask the user** — never invent it. **Compensation and reason-for-
leaving are sensitive**: include exact figures only with the user's explicit go-ahead
(offer a range or "happy to discuss" framing otherwise).

## Phase C — Draft

### Reply mode
Follow the **reply-precision rule** (guidelines):
- Address **every** item the thread asks — miss none.
- Include **nothing** that wasn't asked — no extra pitching or unsolicited detail.
- Mirror the sender's tone, formality, and structure. Keep it tight and professional.

### New mode
Draft from the user's stated goal and context per the channel norms. Then **review it
against its purpose** (guidelines' new-message checklist) and, if a must-have is missing
(e.g. a networking note with no clear ask), tell the user what's missing and why — as a
suggestion. Let them decide whether to add it before finalizing.

## Phase D — Humanize

Run the draft through the **`ghostwriter`** agent so it reads naturally for the channel
(no AI tells, no em dashes; ≤120 words for LinkedIn, brief for WhatsApp, concise for
email), preserving every fact and the precise answers.

## Phase E — Respond

Present the final draft (subject line for email; plain text for LinkedIn/WhatsApp), plus
any review notes from Phase C. Offer light variants if useful (shorter/warmer). Remind the
user this is a draft to send themselves — the skill does not send anything.
