---
description: Save your job-search logistics for recruiter replies — notice period, comp, reason for leaving, preferences (all optional, stored locally) (career-forge).
argument-hint: "[optional: paste any details you already have]"
---

Invoke the **recruiter-brief** skill to collect and persist the user's job-search
logistics and preferences.

User-provided input (may be empty): $ARGUMENTS

Follow the skill's pipeline:
1. If a brief already exists in career-forge memory, load it and offer to update/fill
   gaps. Tell the user everything is optional and stored locally.
2. Walk the sections — current situation; notice & availability; reason for a move;
   current compensation; expected compensation; work authorization & location; search
   targets & preferences — collecting only what the user offers. If they pasted details
   above, parse those first and only ask for what's missing. Never pressure for a field.
3. Persist to `~/.career-forge/recruiter-brief.md` (update in place), then summarize what
   was saved vs. left blank. Treat compensation and reason-for-leaving as sensitive:
   stored locally, disclosed later only at the user's explicit say-so.
