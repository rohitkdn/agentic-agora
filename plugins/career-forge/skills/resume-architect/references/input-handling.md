# Input handling

How to intake each of the four input modes. Detect the mode from what the user provides;
merge modes when more than one is given.

## 1. Existing resume (PDF / DOCX / text)

- **PDF** — extract text. Use the `pdf` skill if available; otherwise a text
  extractor. If the PDF is scanned/image-only, run OCR (pdf skill) or ask the user to
  paste the text.
- **DOCX** — extract via the `docx` skill if available, else convert.
- **Plain text / pasted** — use directly.

Then: parse into the profile schema, and treat every line as a *claim to interrogate*
in Phase C — do not assume the existing resume is accurate or well-framed. Extract the
target role from the title line and seniority signals (see role calibration).

## 2. Start from scratch (Q&A)

No document. Drive the full discovery interview from zero (Phase C). Open by
establishing the target role first, then walk chronologically through roles/projects,
one question at a time.

## 3. Repositories (directory path or ZIP) — technical roles only

Code mining is **only meaningful for technical roles** (software, data/ML, platform,
security, etc.). For HR, sales, finance, marketing, PM, and other non-technical roles,
skip this entirely — there's no code to mine. Those roles bring evidence through the
interview and any documents they share (program plans, dashboards, decks, funnel/HRIS
exports); handle those as artifacts to discuss, not to git-analyze.

For technical roles:
- **Directory path** — attempt to read it. If it is **not accessible** (outside the
  sandbox, permission denied, doesn't exist), **ask the user to attach a ZIP** of the
  repo(s) instead. Do not silently give up.
- **ZIP(s)** — unpack to the scratchpad and analyze.

Analysis targets (Phase D):
- Languages, frameworks, architecture, and notable subsystems.
- **Ownership evidence** where the artifact allows it — `git log` author counts and date
  ranges, commit patterns, CODEOWNERS. **If the code was primarily written by someone
  else, tell the user plainly and ask what their actual involvement was.** Then it's
  their call: reframe honestly, or claim more while accepting the flagged interview risk
  (per the honesty stance). You inform and warn; you don't decide for them.
- Per-artifact report → confirm each inference with the user before it enters the profile.

Read-only commands that help: `git -C <repo> shortlog -sne`,
`git -C <repo> log --author=<email> --oneline | wc -l`,
`git -C <repo> log --format='%ad' --date=short | sort | sed -n '1p;$p'`.

## 4. Nothing provided

Show the input menu (in SKILL.md Phase A) and wait for the user to choose. Do not start
interviewing until an input mode is selected — though "start from scratch" is itself a
valid choice that begins the interview.

## Combined inputs

Common and encouraged: existing resume **+** repos, or existing resume **+** from-scratch
gaps. Merge all sources into one profile; when sources conflict, ask the user which is
correct.
