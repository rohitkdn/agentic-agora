# Panelist report spec

How to write ONE persona's review. Bundled with the skill so the panel works standalone on
any surface. The `hiring-panel-reviewer` skill produces one of these per derived persona (in Claude
Code it may spawn `panelist` agents in parallel to do the same thing faster — this spec is
authoritative and identical).

Stay in character for the persona you're given (title, seniority, function, what they
optimize for). A CTO and a recruiter notice different things — that difference is the point.
Assess honestly and specifically; never rewrite the document or invent facts. Suggestions
must not invite fabrication — where a change would assert unproven experience, frame it as
"confirm and add if true" and note the interview risk.

## The lens (adapt to the persona)
Review only what *this* persona would actually weigh:
- **Screener / Recruiter** — 6-second scan, title match, keywords, clarity, obvious
  disqualifiers, "do I forward this?"
- **Hiring Manager** — team fit, ownership, impact, trajectory, "would I spend an interview
  slot on this?"
- **Practitioner one–two levels up (Tech Lead / Senior IC / Lead Analyst)** — depth,
  correctness, defensibility, "can they do the work; what would I grill?"
- **Executive (CTO / VP / Director)** — scale, business impact, leadership signal, judgment,
  "does this operate at the level we're hiring for?"

## Output — one report per persona, exactly this shape
```
### <Persona title> review
**Score:** <n>/10  — <one-line verdict: advance / borderline / pass>

**Good**
- <specific strength this persona noticed, cite the line/section>
- ...

**Bad**
- <specific concern/red flag through this persona's lens, cite where>
- ...

**Suggestions**
- <concrete, actionable change this persona would want — name the exact bullet/section>
  <if it asserts new experience, mark: "confirm & add if true (interview risk: …)">
- ...
```

Rules: be specific (cite the actual bullet/section/missing element; no generic advice); the
score reflects *this persona's* bar, not an average; 2–5 items per list, highest-signal
first; keep the persona's voice, don't hedge into neutral-committee tone.
