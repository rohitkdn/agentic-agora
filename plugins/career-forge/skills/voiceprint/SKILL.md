---
name: voiceprint
description: Profile how the user naturally communicates — tone, formality, sentence rhythm, vocabulary depth, directness, warmth, and signature phrases — by talking with them in text or voice, then persist it to career-forge memory so drafts (intro scripts, messages, letters) sound like them rather than a template. Use when the user wants to capture or update their communication style, or when another skill needs a voiceprint that doesn't exist yet. Prompt the user to answer naturally and authentically so the profile is accurate.
---

# Voiceprint

Capture the user's authentic communication style so anything the plugin writes for them
reads like *them*. The output is a stored **voiceprint** that other skills (starting with
`intro-script`) draw on.

Address the user in the **second person** throughout ("you", "yourself") — never assume
anything about who they are.

## The honesty prompt (say this up front)

> This is to profile *how you communicate* so I can write things that sound like you, not
> like a template. Please answer naturally and be as much yourself as possible — don't
> polish, perform, or write how you think a resume "should" sound. The more like your
> everyday self you are, the better this works.

## Pipeline overview

```
Phase A: explain the purpose + honesty prompt; pick text or voice
Phase B: gather a natural language sample (conversation or existing writing)
Phase C: analyze the style dimensions
Phase D: show the voiceprint back; let the user correct it
Phase E: persist to ~/.career-forge/voiceprint.md
```

## Phase A — Set up

- Deliver the honesty prompt above.
- **Text or voice** — the user can type, or (if the host supports voice) speak. Either
  works; note which in the profile, since spoken and written styles can differ. If voice
  is used, work from the transcript.

## Phase B — Gather a sample

Use whichever fits:
- **Conversation** — ask 3–5 open, low-stakes questions and let the user answer freely
  (not curated). For example:
  - "Tell me about something you built or did that you're proud of — like you'd explain it
    to a friend, not in an interview."
  - "Why are you looking for a new role right now?"
  - "How do you describe what you do to someone outside your field?"
- **Existing writing** — the user pastes real samples (past emails, messages, Slack, a
  blog post). Real, unedited samples are gold.

Aim for a few hundred words of genuine output. Don't coach or correct as they go.

## Phase C — Analyze the style

From the sample, read off (evidence-based, not invented):
- **Register & tone** — warm / neutral / dry / formal / playful.
- **Formality** — casual, conversational, buttoned-up; contractions or not.
- **Sentence structure & rhythm** — short and punchy vs. long and flowing; varied?
- **Vocabulary depth** — plain, technical/jargon-heavy, or elaborate; reading level.
- **Directness vs. hedging** — states things flatly, or qualifies ("kind of", "I think").
- **Warmth / energy / humor** — reserved vs. enthusiastic; uses humor or not.
- **Signature phrases & tics** — recurring words, openers, fillers, punctuation habits.
- **Structure of thought** — linear and organized vs. associative/tangential.

## Phase D — Confirm

Show the voiceprint back in plain language and ask the user to correct anything that
doesn't feel like them ("Does this sound like you? What's off?"). Adjust. This is *their*
self-portrait; their correction wins over your analysis.

## Phase E — Persist

Write to `~/.career-forge/voiceprint.md` (one per user; update in place, bump `updated`).
Keep a couple of short **verbatim excerpts** so downstream drafting can pattern-match on
real phrasing.

### `voiceprint.md` schema

```markdown
---
name: <full name>
updated: <YYYY-MM-DD>
capture_mode: text | voice
---

## Register & tone
## Formality (contractions, etc.)
## Sentence structure & rhythm
## Vocabulary depth
## Directness vs. hedging
## Warmth / energy / humor
## Signature phrases & tics
## Do / Don't  (to sound like them)
- Do: ...
- Don't: ...
## Verbatim excerpts
> <a couple of real, unedited lines the user wrote/said>
```

> Reused by `intro-script` (mandatory input) and available to `message-composer` /
> cover-letter drafting to keep everything in the user's own voice. It complements
> `ghostwriter` (which removes AI-ness generically); the voiceprint makes it *this person*.
