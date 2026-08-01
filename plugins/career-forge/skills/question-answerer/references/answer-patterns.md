# Question types & answer patterns

The taxonomy `question-answerer` classifies against, the shape of a good answer for each
type, and default lengths when the form doesn't state one.

## Taxonomy

| Type | Looks like | Usual source |
|------|-----------|--------------|
| **Logistics** | notice period, earliest start date, current location, willing to relocate, on-site days | `recruiter-brief.md` |
| **Compliance** | work authorization, sponsorship needed, non-compete, background check, previously employed here | user only (see below) |
| **Compensation** | current CTC, expected CTC, equity expectations | `recruiter-brief.md` (sensitive) |
| **Experience** | "describe a time you…", "walk us through a project", "biggest technical challenge" | `profile.md` |
| **Skill / technical** | "how would you approach X", "rate your experience with Y", short take-home prompts | `profile.md` + user |
| **Motivation** | why this company, why this role, why now, why leaving | user + company research |
| **Self-assessment** | strengths, weaknesses, how peers describe you, working style, feedback you've acted on | `profile.md` + user |
| **Preference** | remote vs hybrid, team size, IC vs management track, what you want next | `recruiter-brief.md` + user |
| **Voluntary / EEO** | race, gender, veteran status, disability, self-identification | **never answer for the user** |

## Patterns by type

### Logistics
Direct and short. State the fact, add a qualifier only if it's real ("30 days, negotiable
to 45"). No narrative. One or two lines.

### Compliance
Answer **only** from what the user has explicitly stated — never infer authorization,
notice terms, or history from context. Use the form's own vocabulary (if it asks
"Do you now or will you in the future require sponsorship?", answer that question, not a
neighbouring one). If it isn't in memory, ask; leave it unanswered rather than guess. A
wrong answer here can disqualify an application or void an offer later.

### Compensation
Never put an exact figure in a draft without the user's explicit go-ahead. Default to what
the brief stores; if that's a range, use the range. If the user would rather not disclose,
offer: "Open to discussing once I understand the scope and level" — but note that some
forms make the field mandatory, in which case a range beats a refusal.

### Experience (behavioral)
Compressed STAR, weighted to result:
1. One line of situation and your role in it.
2. What **you** did — the decision, not the team's summary.
3. The outcome with a number from `profile.md`.
4. One line of what you'd do differently, only if the question asks for reflection.

Use first person singular for your own work. If the profile's interview-risk notes flag the
evidence as thin, keep the framing the user chose and add a note.

### Skill / technical
Lead with your actual depth, not a self-rating adjective. "Four years, three production
services, owned the migration off X" beats "Expert". If the question asks *how you'd
approach* something, give the approach in 3–5 steps and name a real constraint you'd check
first. Don't bluff depth the profile doesn't support — say the honest level and what you'd
need to ramp.

### Motivation
This is the one type memory usually can't answer. Needs, in order:
1. Something **specific and verifiable** about the company (a product, a problem, a public
   engineering decision) — ask the user, or ask what drew them to apply.
2. The link to their own track record, one proof point.
3. Why now, if the question asks.

No flattery, no mission-statement echo, no "I've long admired". If the user has nothing
company-specific to say, tell them the answer will read generic and ask for one detail.

### Self-assessment
Concrete over modest-brag. A weakness answer names a real one and the correction the user
actually made. A strengths answer names the thing and points at evidence. Avoid the
"my greatest weakness is that I care too much" shape — it reads as evasion.

### Preference
State the preference, then the flexibility, then the reason if it's short. Don't hedge into
meaninglessness; a form asking for a preference wants one.

### Voluntary / EEO
Do not answer. Tell the user the question is voluntary, that it's theirs to fill in, and
that declining to self-identify is a normal option on every such form.

## Default lengths (when the form states no limit)

| Surface | Per answer |
|---------|-----------|
| Application-form short field | 40–80 words |
| Application-form essay ("why us") | 120–200 words |
| Email questionnaire | 2–4 sentences per question |
| HR/ATS portal dropdown-adjacent text | one line |
| Take-home written round | follow the prompt's own instruction; default 200–400 words |
| Post-interview written follow-up | 100–150 words |

When a limit **is** stated, treat it as a ceiling, not a target — landing at 70–90% of the
cap reads better than scraping it.

## Always

- Answer the question that was asked, not the one you'd rather answer.
- One concrete proof point per answer; spread different proof points across the set.
- No em dashes, no marketing language, no repeating the question back.
- No fabrication — facts come from memory or the user.
- Drafts only; the user submits.
