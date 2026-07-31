# Discovery & writing rules

The interview mechanics (Phase C) and the writing rules (Phase F), adapted per target
role.

## Interview mechanics

- **One question at a time.** Never batch. Drill deeper when an answer is vague.
- **Challenge unmeasured claims.** "improved X" → *by how much? from what baseline?
  measured how? over what period?*
- For every project / program / initiative, establish:
  problem solved · exact role & ownership · key decisions the user drove · the hardest
  problem in it · scale (in the function's units) · measurable outcomes · business
  impact · team size · mentorship · cross-functional work.
- **Periodically summarize** what you've learned and list the open gaps.
- **Generate drill-downs at runtime** — probe the mechanics a practitioner one level up
  would probe. Patterns (derive the real role's equivalents):
  - Engineer → message queue: ordering, retries, idempotency, DLQ, throughput.
  - HR → appraisal cycle: rating calibration, manager enablement, dispute handling,
    completion rate.
  - Data analyst → dashboard: metric definitions, refresh cadence, adoption, a decision
    it changed.
  - Recruiter → pipeline: sourcing channels, funnel conversion, time-to-fill,
    offer-accept rate.
  - PM → launch: hypothesis, success metric, rollout, what got cut and why.

## Scale units by function

Users/requests/QPS (eng) · headcount supported/req filled/attrition (HR) · datasets/
rows/dashboard adoption (analytics) · pipeline size/time-to-fill/offer-accept (recruiting)
· budget managed/money moved (finance) · MAU/adoption/revenue (PM).

## Honesty stance (recap)

The user decides what to claim. You **warn** about interview risk when evidence is thin,
keep the document self-consistent, and label estimates vs. hard numbers — but you do
**not** refuse or water down claims the user wants to keep. See the SKILL.md "Honesty
stance" section; it governs.

## Writing rules

- **Bullet formula:** Action + Method/Implementation + Scale + Business Impact, in the
  function's own vocabulary. Lead with the outcome ("Cut X from 54% to 16% by…").
- **Bold every verified metric** so a screener catches 4–6 impact numbers in a 6-second
  page-1 scan.
- **Vary strong verbs** appropriate to the function; no verb dominating; no generic
  bullets ("worked on", "responsible for"); no AI puffery ("pioneered",
  "spearheaded synergies").
- **Precision over drama:** "drove the build-vs-buy decision" ≠ "replaced <vendor>";
  claim exactly what happened.
- **Make trade-offs explicit** ("trading a modest wait-time increase for match
  quality") — pre-empting the obvious interviewer question signals seniority.
- **Summary:** ≤4 lines, thesis-framed (one professional identity, not a project list),
  with the 2–3 headline numbers in bold.
- Compress roles older than ~6 years to 1–2 bullets. Personal/volunteer/side work goes
  in a "Side Projects" (or function-appropriate) section with adoption/outcome evidence,
  never mixed into employment bullets.
- Mentorship with concrete outcomes ("mentee now …") beats "mentored juniors".
- **Project/section headings use a colon, not an em dash** — `Payments Platform: real-time
  payouts`, never `Payments Platform — real-time payouts`.

> These are the drafting targets. Final polish is enforced by the **`ghostwriter`
> agent** (Phase G), which strips any remaining AI-ness (buzzwords, em dashes, uniform
> rhythm) before the `typesetter` renders. Draft cleanly; ghostwriter is the safety net,
> not a license to write robotically.
