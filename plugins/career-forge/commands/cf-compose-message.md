---
description: Draft an email or LinkedIn/WhatsApp message — reply to one you received, or compose a new one (career-forge).
argument-hint: "[paste the message to reply to, or describe the message you want to send]"
---

Invoke the **message-composer** skill to draft an email or message for the user to send.

User-provided input (may be empty): $ARGUMENTS

Follow the skill's pipeline:
1. Classify: is the input a **message to reply to** (Reply) or a **new message** to
   compose (New)? Determine the channel (email · LinkedIn · WhatsApp) — infer or ask.
2. Load context from career-forge memory (`profile.md` + `recruiter-brief.md`). Answer
   from memory where possible; ask the user for any needed fact that's missing; never
   invent. Treat compensation and reason-for-leaving as sensitive — exact figures only
   with the user's explicit go-ahead.
3. Draft:
   - **Reply** → address exactly what the thread asks, nothing more or less; mirror tone;
     precise and professional.
   - **New** → draft from the user's context, then review against the message's purpose
     and suggest anything missing (don't force).
4. Run the draft through `ghostwriter` to humanize for the channel.
5. Present the draft (+ review notes) for the user to send. **Do not send anything.**
