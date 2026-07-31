---
description: Strip AI-ness from any text — resume, cover letter, email, LinkedIn message, anything (career-forge).
argument-hint: "[text to rewrite, or a file path — or attach a file]"
---

Invoke the **humanize** skill on the user's content to make it read as authentically
written by a real person. This is **standalone and context-independent** — do NOT load the
career profile, run role calibration/gap analysis, or render LaTeX. Just humanize what's
given and hand it back.

## Input (may be empty)
$ARGUMENTS

- If the argument is **text**, rewrite it directly.
- If it's a **file path** (or a file is attached), read the file and rewrite its contents.
- If nothing was provided, ask the user to paste the text or attach/point to a file.

Follow the `humanize` skill: strip AI tells (marketing buzzwords, em dashes, perfect
transitions, uniform rhythm, empty confidence) while preserving every fact, metric, name,
keyword, and technical term; never invent, exaggerate, or weaken anything. Return the
rewritten content in the **same format** as the input; for a file, offer to save a
`<name>-humanized.<ext>` copy (don't overwrite the original without consent).
