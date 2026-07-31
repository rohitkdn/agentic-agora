# ATS scoring rubric

The rubric for scoring a document against automated screening. Bundled with the skill so it
works standalone on any surface. Synthesized from the most-used open-source ATS checkers
(ats-screener, Beat-The-ATS, ats_resume_optimizer, ATS-Scoring-System, ResumeAtsChecker) —
it mirrors how real platforms (Workday, Taleo, iCIMS, Greenhouse, Lever, SAP SuccessFactors)
behave.

**Report and recommend; do not fabricate.** Never tell the user to insert a keyword or
claim they haven't confirmed — flag it as a gap for the user to decide on. Preserve every
real fact and metric.

## Step 1 — Parse like an ATS actually would
If a compiled **PDF** exists, extract its text the way a parser does and review *that* (not
the pretty layout):
```
pdftotext -layout <file>.pdf - | head -200      # layout-aware parser view
pdftotext <file>.pdf - | head -200              # raw reading order (closer to Taleo/Lever)
```
Red flags in extracted text: garbled/missing sections, content out of order (columns),
contact info absent (buried in a header/footer — Workday and many parsers skip those),
ligatures/odd glyphs, dates detached from roles. If the doc is text/`.tex`, review the
source directly. Scanned/image PDFs = near-zero parse; flag immediately. (If `pdftotext`
isn't installed, review the source/text and note the parse check was skipped.)

## Step 2 — Score the five dimensions (0–100 each)
1. **Formatting / parseability** — single column; no tables, text boxes, multi-column
   layouts, images, icons, charts; standard fonts; machine-readable dates
   (`Mon YYYY – Mon YYYY`); nothing load-bearing in headers/footers; text-based PDF.
2. **Sections & headings** — standard, detectable headings: Contact, Summary, Experience,
   Skills, Education (creative names like "Where I've Made Impact" hurt).
3. **Keyword match** *(Targeted; in General, judge against role norms)* — extract the JD's
   required skills/tools/qualifications and match them (exact + stemmed + semantic). Compute
   `match% = matched required keywords / total required keywords`. List the **missing
   critical keywords**. Check the **job-title line** aligns with the JD's title (a top
   ranking signal in Taleo/Workday).
4. **Experience quality** — quantified achievements, strong varied action verbs, recency
   weighting, ownership clarity.
5. **Education / qualifications** — required degree/certs present and detectable.

## Step 3 — Composite score & verdict
Use the weighting for the mode (each sums to 100 → 0–100 composite):
- **Targeted** (JD present): `Formatting 25 · Sections 15 · Keywords 30 · Experience 20 · Education 10`.
- **General** (no JD — don't rest the largest weight on an unanchored "role norms" guess):
  `Formatting 30 · Sections 20 · Keywords 10 · Experience 30 · Education 10`.

Verdict bands (from Beat-The-ATS): **≥ 80** strong, likely to pass · **50–79** at risk, fix
first · **< 50** high rejection probability, needs rework.

## Step 4 — Report (in this order)
1. **Scorecard** — table: dimension · score · one-line reason. Then composite + verdict.
2. **Missing critical keywords** (Targeted) — JD terms absent from the doc, each marked as a
   gap to confirm (do not auto-insert).
3. **Prioritized fixes** — highest-impact first, each concrete ("move phone/email out of the
   header into the body", "group a Skills line X, Y, Z if you can defend them", "quantify
   the migration bullet"). Note which are **mechanical** (formatting/headings — safe to
   apply) vs. **content/keyword** (assert experience — confirm with the user first).

No generic advice ("use keywords") — name the exact keyword, line, or section.
