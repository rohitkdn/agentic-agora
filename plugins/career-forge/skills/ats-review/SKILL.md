---
name: ats-review
description: Score a resume or cover letter for ATS (Applicant Tracking System) compatibility, optionally against a specific job description, and apply the fixes. Use when the user wants to check whether a document will pass automated screening, get an ATS score, or see which JD keywords are missing. Scores against a bundled rubric, presents a 0–100 scorecard with prioritized fixes, and offers an analyze → fix → re-score loop. Self-contained — works on any document (file or text), independent of career-forge memory.
---

# ATS Review

Check a document against automated screening and help the user raise the score. **This
skill is self-contained:** the full scoring rubric is bundled at
[references/rubric.md](references/rubric.md), so you can score directly without any external
agent. (In Claude Code you *may* delegate to the `ats-reviewer` agent for isolation, but the
bundled rubric is authoritative and identical.)

## Pipeline overview

```
Phase A: intake the document (file or text) + optional JD (text or URL)
Phase B: score against references/rubric.md → scorecard + missing keywords + fixes
Phase C: present the report
Phase D: offer to apply fixes → re-score (loop until the user is satisfied)
```

## Phase A — Intake

- **Document** — a resume or cover letter as a file (PDF/DOCX/`.tex`/text) or pasted text.
  Prefer the compiled **PDF** when available, so the agent can parse it the way an ATS
  would. If nothing is given, ask for the document.
- **Job description** *(optional but recommended)* — pasted text or a URL. With a JD, the
  review is **Targeted** (keyword/role match scoring); without one, it's **General** (ATS
  readiness against role norms). If a URL is gated, ask the user to paste it (fetch it first
  if you have web access).

This skill is **context-independent** — it does not require a career-forge profile. If the
document happens to be a career-forge output, fixes can still flow back into
`resume-optimizer` / `resume-architect`, but that's optional.

## Phase B — Score against the bundled rubric

Follow [references/rubric.md](references/rubric.md): parse the document as an ATS would
(`pdftotext` for PDFs; review the source if it's text/`.tex` or the tool is absent), score
the five dimensions, apply the mode's weighting (General vs. Targeted), and produce the
composite 0–100, verdict, missing critical keywords, and prioritized fixes. Do the scoring
yourself from the rubric — no external agent is required.

## Phase C — Present the report

Show the user:
- the **scorecard** (dimension scores, composite, verdict band),
- **missing critical keywords** (Targeted), each as a gap to confirm — never presented as
  something to blindly stuff in,
- the **prioritized fix list**.

## Phase D — Fix loop (offer, don't force)

Ask whether to apply the fixes. Respect the mechanical/content split from the rubric:
- **Mechanical fixes** (formatting, heading names, moving contact info out of a header,
  reordering sections) — apply directly to the source/`.tex` (re-render via `typesetter` in
  Claude Code if it's a `.tex`).
- **Content/keyword fixes** — these assert experience, so **confirm with the user first**
  (honesty stance: warn about interview risk, never insert an unconfirmed claim). If the
  user has the experience, capture it; if this is a career-forge resume, route the change
  through `resume-optimizer` so memory rules are respected.

Re-score against the rubric after fixes to show the improved number. Loop until the user
stops.

> Note: a high ATS score is necessary, not sufficient — it does not mean the content is
> honest or interview-defensible. Keep the honesty stance in front of the score.
