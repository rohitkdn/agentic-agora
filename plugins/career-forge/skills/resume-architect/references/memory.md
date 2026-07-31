# Career-forge memory

The plugin persists the user's career profile and every generated document so future
sessions (resume retargeting, cover letters, LinkedIn, interview prep) reuse the same
verified context instead of re-interviewing from zero.

## Location

Store under the user's home directory so it survives across projects and sessions:

```
~/.career-forge/
├── profile.md                 # the master career profile (one per user)
├── recruiter-brief.md         # job-search logistics/comp/preferences (recruiter-brief skill; sensitive)
├── voiceprint.md              # the user's communication style (voiceprint skill)
├── index.md                   # human-readable list of stored outputs
└── outputs/
    ├── rohit-kadiyan-resume.tex               # resume DEFAULT (latest; overwritten each time)
    ├── rohit-kadiyan-resume.pdf
    ├── rohit-kadiyan-resume-2026-07-31.tex    # resume DATED snapshot (kept as history)
    ├── rohit-kadiyan-resume-2026-07-31.pdf
    ├── rohit-kadiyan-resume-google.tex        # company-tailored resume default + dated pair
    ├── rohit-kadiyan-resume-google.pdf
    ├── rohit-kadiyan-cover-letter-sezzle.tex  # cover letter (single file per company)
    ├── rohit-kadiyan-cover-letter-sezzle.pdf
    └── ...
```

### At rest & sensitivity

All of these are **plaintext, unencrypted** files under the user's home directory — nothing
is sent anywhere. `recruiter-brief.md` holds the most sensitive data (compensation, reason
for leaving); the `recruiter-brief` skill discloses the plaintext-at-rest fact before saving
comp, prefers ranges over exact figures, and `chmod 600`s that file. `profile.md` and
`voiceprint.md` are personal but lower-risk. The user can delete any file at any time
(`rm ~/.career-forge/<file>`). Never commit this store to a repo — it lives outside the
project, and the `career-forge-data/` fallback is gitignored.

Create `~/.career-forge/` and `~/.career-forge/outputs/` if they don't exist. If the
home directory isn't writable in the host, fall back to `./career-forge-data/` in the
working directory and tell the user where it landed.

**On session start, read `profile.md` if it exists** and offer to reuse/update it rather
than starting the interview over.

## `profile.md` schema

```markdown
---
name: <full name>
updated: <YYYY-MM-DD>
target_roles: [<role/level>, ...]     # roles this profile has been aimed at
resume_pages: 2                       # user's preferred resume length (default 2)
---

## Contact
name · title line · phone · email · city, country · linkedin · (github/portfolio)

## Target & personas
- Target role/level:
- Screener / Interviewer / Hiring-manager personas (derived):

## Experience
### <Company> — <role subtitle> — <City> — <Mon YYYY – Mon YYYY>
- Project/Program/Initiative: <name>
  - <outcome-first bullet with **metric**>   <!-- TODO: <missing metric> -->
- Team & Org Contributions:
  - ...

## Side Projects / Additional Initiatives
- <project> | <stack> | <year> — <outcome/adoption>

## Skills  (grouped by the target function's categories)
- <Category>: ...

## Education
- <Institution> — <degree/level> — <City> — <YYYY–YYYY>

## Metric TODOs   (priority-ordered)
- [ ] <metric to obtain> — strengthens <bullet>

## Interview-risk notes
- <claim> — evidence status, safer framing if needed
```

## Output file naming (convention)

Let `<slug>` be the user's full name in kebab-case, taken from `profile.md` `name`
(e.g. `Rohit Kadiyan` → `rohit-kadiyan`), and `<company>` the target company kebab-cased.

| Document | Base name |
|----------|-----------|
| Resume — base (no target company) | `<slug>-resume` |
| Resume — tailored to a company | `<slug>-resume-<company>`  (e.g. `rohit-kadiyan-resume-google`) |
| Cover letter | `<slug>-cover-letter-<company>`  (e.g. `rohit-kadiyan-cover-letter-sezzle`) |

**Resumes — always write TWO copies** of each of `.tex` and `.pdf`:
1. **Default (latest):** `<base>.{tex,pdf}` — overwrites the previous default so the
   undated canonical file always points to the newest version (`rohit-kadiyan-resume.pdf`,
   `rohit-kadiyan-resume-google.pdf`).
2. **Dated snapshot:** `<base>-<YYYY-MM-DD>.{tex,pdf}` — kept as history, never overwritten
   (`rohit-kadiyan-resume-2026-07-31.pdf`).

**Cover letters — one file** per company, `<slug>-cover-letter-<company>.{tex,pdf}`;
regeneration overwrites it (no dated copy).

## Writing rules for memory

- **One profile per user**; update it in place (bump `updated`), don't fork copies.
- Store the LaTeX **source as text** always; store the **PDF** when compilation succeeded.
  Kebab-case, no spaces. Follow the naming convention above.
- Append a one-line entry to `index.md` for each generated **default** file (not the dated
  snapshots): `- outputs/<file> — <role> @ <company>, <date>`
- Record the honesty-stance decisions (what the user chose to keep despite thin
  evidence) in the profile's interview-risk notes, so a later session doesn't
  re-litigate them — this is context, not judgment.

## Base profile vs. tailored variants (resume-optimizer)

The `profile.md` is the **canonical base**, owned by resume-architect. Job-specific
tailoring (from `resume-optimizer`) must not corrupt it:

- **Base is canonical.** JD-specific emphasis, keyword matching, and re-framing live only
  in the generated output under `outputs/` — never written back into `profile.md`.
- **Enrichment is additive and opt-in.** When tailoring uncovers genuinely new *facts*
  (e.g. a skill the user does have but hadn't mentioned), the skill asks the user Yes/No
  before adding them. On Yes, **append** the new facts and bump `updated`; never modify or
  re-frame existing entries. On No, leave `profile.md` untouched.
- Every tailored resume is just another set of files in `outputs/`
  (`<slug>-resume-<company>` default + dated pair), distinct from the base
  (`<slug>-resume`).

> Note: this is the **plugin's own data store** for the user's career artifacts. It is
> separate from Claude Code's assistant memory. Keep career documents here.
