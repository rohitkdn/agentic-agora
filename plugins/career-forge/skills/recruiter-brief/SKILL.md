---
name: recruiter-brief
description: Collect and persist the candidate's job-search logistics and preferences — current company & role, notice period and last working day, reason for leaving, detailed current and expected compensation, work authorization, location/remote and relocation preferences, availability, and target roles/companies. Everything is optional. Use when the user wants to save or update these details so they're ready to reuse when replying to recruiter outreach. Stored locally in career-forge memory as recruiter-brief.md; sensitive fields (comp, reason for leaving) never leave the machine and are only shared with the user's explicit say-so.
---

# Recruiter Brief

Capture the details recruiters ask for, once, so the user can reuse them when replying to
outreach instead of re-typing them every time. This is a **structured intake**, not an
interview — collect what the user offers, skip anything they don't.

**Everything is optional.** Never pressure the user for a field. "skip" / "n/a" / silence
on any item is fine. This is form-filling, so it's okay to present a section's questions
together and let the user answer in bulk or paste what they have.

## Privacy

- The brief is stored **locally** in the plugin's own memory (`~/.career-forge/`), the
  same place as the resume profile. It is not sent anywhere.
- **Plaintext at rest.** `recruiter-brief.md` is an unencrypted Markdown file on disk. Say
  this plainly before saving compensation, and let the user choose what to record:
  - Prefer **ranges** ("base 40–45L", "expected 20–25% up") over exact figures if they'd
    rather not commit precise numbers to disk.
  - Anything they skip simply isn't stored.
- On write, restrict the file's permissions: `chmod 600 ~/.career-forge/recruiter-brief.md`
  (owner read/write only). Tell the user they can delete it anytime with
  `rm ~/.career-forge/recruiter-brief.md`.
- **Compensation** and **reason for leaving** are sensitive. Save them if the user wants,
  but when this brief is later used to draft a recruiter reply, treat those as
  **disclose-only-if-the-user-says-so** — surface them and let the user decide what goes
  into any message. Never auto-share comp figures.

## Pipeline overview

```
Phase A: load any existing brief (update in place) + explain it's all optional/local
Phase B: walk the sections, collecting only what the user gives
Phase C: persist to ~/.career-forge/recruiter-brief.md; confirm saved vs. left blank
```

## Phase A — Open

If `~/.career-forge/recruiter-brief.md` exists, load it and offer to update/fill gaps
rather than starting over. Tell the user: it's all optional, stored locally, and handy
later for recruiter replies.

## Phase B — Collect (all fields optional)

Go section by section. Capture whatever the user provides; move on when they skip.

**Current situation**
- Current company · current title · location · employment status (employed · serving
  notice · between roles · open/passive).

**Notice & availability**
- Notice period length · currently serving? · last working day (if serving) · earliest
  start date · interview availability (times/timezone) · notice buy-out/negotiable?

**Reason for a move** *(sensitive)*
- Why leaving / what they're looking for that they don't have now. Keep it in the user's
  own words; this is for their reference, not a value judgment.

**Compensation — current** *(sensitive; capture only what's offered)*
- Currency · base · bonus (target % and/or last actual) · equity/RSUs (value, grant vs.
  vesting, refreshers) · sign-on/other · benefits worth noting · total comp · whether the
  user considers this confidential.

**Compensation — expected** *(sensitive)*
- Target base (or range) · target total · equity expectations · minimum acceptable /
  walk-away · flexibility/negotiability · any comp questions to ask the recruiter.

**Work authorization & location**
- Work authorization / visa status · sponsorship needed? · current location · open to
  relocation (where?) · remote / hybrid / onsite preference · time-zone constraints.

**Search targets & preferences**
- Target roles/titles · target companies or industries · company size/stage preference ·
  dealbreakers · what would make them say yes · preferred contact method · job-search
  status (actively looking · open · not looking).

Add or skip fields freely — the list is exhaustive on purpose, not a checklist to force.

## Phase C — Persist & confirm

Write to `~/.career-forge/recruiter-brief.md` using the schema below (omit blank fields
rather than writing empty placeholders). One brief per user; **update in place** and bump
`updated`. After writing, **`chmod 600`** the file (owner-only). Then summarize what was
saved and what's still blank, remind the user it's plaintext on disk (deletable anytime),
and note that `message-composer` will pull from here for recruiter replies.

### `recruiter-brief.md` schema

```markdown
---
name: <full name>
updated: <YYYY-MM-DD>
search_status: <actively looking | open | not looking>
---

## Current situation
- Company · Title · Location · Employment status

## Notice & availability
- Notice period · Serving? · Last working day · Earliest start · Interview availability

## Reason for a move
- <in the user's words>

## Compensation — current   <!-- sensitive; confidential: yes/no -->
- Currency · Base · Bonus · Equity/RSUs · Sign-on/other · Total

## Compensation — expected  <!-- sensitive -->
- Target base/range · Target total · Equity · Minimum acceptable · Negotiable?

## Work authorization & location
- Authorization/visa · Sponsorship needed · Location · Relocation · Remote/hybrid/onsite

## Search targets & preferences
- Target roles · Target companies/industries · Company size/stage · Dealbreakers ·
  Preferred contact
```

> This brief pairs with the resume `profile.md` but is kept in a **separate file** because
> it holds sensitive logistics/comp data. See the resume-architect
> [memory reference](../resume-architect/references/memory.md) for the store layout.
