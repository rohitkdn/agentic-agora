# career-forge — Workflows

Every workflow in the plugin, with a diagram and a short walk-through. Diagrams use
**Mermaid** (renders natively in Markdown on GitHub and most agentic hosts — no external
tooling, unlike D2/PlantUML), themed with a consistent modern palette.

> Section headers show commands as `<plugin-slug>:<command>` (e.g. `career-forge:cf-build-resume`) —
> the namespaced form every harness uses.

## Legend

| Shape / color | Meaning |
|---|---|
| ⬛ **dark stadium** | start / entry (a `career-forge:<command>`) |
| 🟦 **sky parallelogram** | user input / document I/O |
| 🟪 **indigo rectangle** | a skill phase (Claude does the work) |
| 🟩 **teal rectangle** | a global agent (`ghostwriter` · `typesetter` · `ats-reviewer` · `panelist`) |
| 🟧 **amber diamond** | a user decision / gate (Yes/No, "Generate?") |
| ⬜ **slate cylinder** | career-forge memory (`~/.career-forge/`) |
| 🟥 **pink rectangle** | redirect / hand-off to another skill |

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','lineColor':'#94a3b8'},'flowchart':{'curve':'basis'}}}%%
flowchart LR
  a([command]):::start --> b[/input/]:::io --> c[skill phase]:::phase --> d[agent]:::agent
  d --> e{decision}:::decision --> f[redirect]:::redirect
  c -. read/write .-> m[(memory)]:::memory

  classDef start fill:#1e293b,stroke:#0f172a,color:#ffffff;
  classDef io fill:#0ea5e9,stroke:#0369a1,color:#ffffff;
  classDef phase fill:#6366f1,stroke:#4338ca,color:#ffffff;
  classDef agent fill:#14b8a6,stroke:#0f766e,color:#ffffff;
  classDef decision fill:#f59e0b,stroke:#b45309,color:#1f2937;
  classDef memory fill:#64748b,stroke:#334155,color:#ffffff;
  classDef redirect fill:#ec4899,stroke:#9d174b,color:#ffffff;
```

---

## System map

How the twelve skills, four global agents, and the memory store relate. Build → Tailor →
Review documents, plus Profile & Comms skills — all sharing the same render agents and
memory store.

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','lineColor':'#94a3b8'},'flowchart':{'curve':'basis'}}}%%
flowchart TB
  subgraph BUILD[Build]
    RA[resume-architect]:::phase
    CLA[cover-letter-architect]:::phase
  end
  subgraph TAILOR[Tailor to a JD]
    RO[resume-optimizer]:::phase
    OCL[cover-letter-optimizer]:::phase
  end
  subgraph REVIEW[Review]
    ATS[ats-review]:::phase
    HP[hiring-panel-reviewer]:::phase
  end
  subgraph PC[Profile &amp; comms]
    RB[recruiter-brief]:::phase
    VP[voiceprint]:::phase
    IS[intro-script]:::phase
    MC[message-composer]:::phase
    QA[question-answerer]:::phase
  end
  subgraph AG[Global agents]
    GW[ghostwriter]:::agent
    TS[typesetter]:::agent
    AR[ats-reviewer]:::agent
    PN[panelist]:::agent
  end
  MEM[(career-forge memory<br/>profile · recruiter-brief · voiceprint · outputs)]:::memory

  RA --> GW
  CLA --> GW
  RO --> GW
  OCL --> GW
  MC --> GW
  QA --> GW
  GW --> TS --> AR
  ATS --> AR
  HP --> PN

  RO -. no JD .-> RA
  OCL -. no JD .-> CLA
  HP -. implement suggestions .-> RO
  HP -. implement suggestions .-> OCL
  IS -. needs profile+voiceprint .-> RA
  IS -. needs profile+voiceprint .-> VP

  RA -. save/read .-> MEM
  CLA -. save/read .-> MEM
  RO -. save/read .-> MEM
  OCL -. save/read .-> MEM
  ATS -. optional .-> MEM
  HP -. read .-> MEM
  RB -. write .-> MEM
  VP -. write .-> MEM
  IS -. read .-> MEM
  MC -. read .-> MEM
  QA -. read .-> MEM

  classDef phase fill:#6366f1,stroke:#4338ca,color:#ffffff;
  classDef agent fill:#14b8a6,stroke:#0f766e,color:#ffffff;
  classDef memory fill:#64748b,stroke:#334155,color:#ffffff;
```

---

## 1 · resume-architect  ·  `career-forge:cf-build-resume`

Build a role-calibrated resume from any input. Interview → choose length (default 2
pages) → assemble profile to fit → humanize → render → ATS-gate → persist. Rendering is
gated on an explicit "Generate my resume." Repos are mined only for technical roles.

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','lineColor':'#94a3b8'},'flowchart':{'curve':'basis'}}}%%
flowchart TD
  S(["career-forge:cf-build-resume"]):::start
  MEM[(memory)]:::memory
  A{Input mode?}:::decision
  A1[/Existing resume<br/>PDF · DOCX · text/]:::io
  A2[/Start from scratch/]:::io
  A3[/Repositories<br/>path or zip · technical/]:::io
  A0[/Nothing → show menu/]:::io
  B[B · Role calibration<br/>derive personas]:::phase
  C[C · Discovery interview<br/>grill · honesty stance]:::phase
  D[D · Evidence analysis<br/>repos · ownership check]:::phase
  E[E · Metrics discipline]:::phase
  PG[/Choose length<br/>default 2 pages/]:::io
  F[F · Assemble profile to fit]:::phase
  G0{Generate my resume?}:::decision
  G[G · ghostwriter<br/>remove AI-ness]:::agent
  H[H · typesetter<br/>compile · verify chosen pages]:::agent
  I[I · ats-reviewer<br/>scorecard + fix loop]:::agent
  J[J · Persist resume<br/>default + dated .tex/.pdf]:::phase

  S --> MEM --> A
  A --> A1 --> B
  A --> A2 --> B
  A --> A3 --> B
  A --> A0 --> B
  B --> C --> D --> E --> PG --> F
  F -. save profile .-> MEM
  F --> G0
  G0 -- not yet --> C
  G0 -- yes --> G --> H --> I --> J
  J -. store output .-> MEM

  classDef start fill:#1e293b,stroke:#0f172a,color:#ffffff;
  classDef io fill:#0ea5e9,stroke:#0369a1,color:#ffffff;
  classDef phase fill:#6366f1,stroke:#4338ca,color:#ffffff;
  classDef agent fill:#14b8a6,stroke:#0f766e,color:#ffffff;
  classDef decision fill:#f59e0b,stroke:#b45309,color:#1f2937;
  classDef memory fill:#64748b,stroke:#334155,color:#ffffff;
```

---

## 2 · cover-letter-architect  ·  `career-forge:cf-write-cover-letter`

Write a one-page cover letter from the stored profile and a target JD. Reuses the profile
instead of re-interviewing; falls back to building one if none exists.

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','lineColor':'#94a3b8'},'flowchart':{'curve':'basis'}}}%%
flowchart TD
  S(["career-forge:cf-write-cover-letter"]):::start
  MEM[(memory)]:::memory
  A[A · Inputs<br/>JD · company · profile]:::phase
  P{Profile exists?}:::decision
  RA[resume-architect<br/>build profile first]:::redirect
  B[B · Draft<br/>hook → proof points → close]:::phase
  G0{Generate my cover letter?}:::decision
  C[C · ghostwriter<br/>remove AI-ness]:::agent
  D[D · typesetter<br/>compile · verify 1 page]:::agent
  E[E · ats-reviewer<br/>Targeted vs JD]:::agent
  F[F · Persist single file<br/>slug-cover-letter-company]:::phase

  S --> A
  A -. read profile .-> MEM
  A --> P
  P -- no --> RA --> B
  P -- yes --> B
  B --> G0
  G0 -- not yet --> B
  G0 -- yes --> C --> D --> E --> F
  F -. store output .-> MEM

  classDef start fill:#1e293b,stroke:#0f172a,color:#ffffff;
  classDef phase fill:#6366f1,stroke:#4338ca,color:#ffffff;
  classDef agent fill:#14b8a6,stroke:#0f766e,color:#ffffff;
  classDef decision fill:#f59e0b,stroke:#b45309,color:#1f2937;
  classDef memory fill:#64748b,stroke:#334155,color:#ffffff;
  classDef redirect fill:#ec4899,stroke:#9d174b,color:#ffffff;
```

---

## 3 · resume-optimizer  ·  `career-forge:cf-optimize-resume`

Tailor the saved resume to a specific JD. Gap analysis → grill on gaps → tailored variant
(base profile stays canonical) → Yes/No additive memory update → render → Targeted ATS
gate. **No JD/company → redirect to resume-architect.**

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','lineColor':'#94a3b8'},'flowchart':{'curve':'basis'}}}%%
flowchart TD
  S(["career-forge:cf-optimize-resume"]):::start
  MEM[(memory)]:::memory
  A[A · Intake JD<br/>text or URL]:::phase
  GUARD{JD or target<br/>company?}:::decision
  RA[resume-architect<br/>build/refresh base]:::redirect
  B[B · Load base profile]:::phase
  P{Profile exists?}:::decision
  RA2[resume-architect first]:::redirect
  C[C · Skills-gap analysis<br/>Covered · Partial · Missing]:::phase
  D[D · Grill on gaps<br/>honesty stance]:::phase
  E[E · Build tailored variant<br/>base NOT overwritten]:::phase
  MUP{"Update memory? (Yes / No)"}:::decision
  MADD[Append new facts only<br/>additive]:::phase
  PG[/Confirm length<br/>default saved pref or 2/]:::io
  G[G · ghostwriter → typesetter<br/>verify chosen pages]:::agent
  H[H · ats-reviewer<br/>Targeted vs JD · fix loop]:::agent
  I[I · Persist resume<br/>default + dated · slug-resume-company]:::phase

  S --> A --> GUARD
  GUARD -- neither --> RA
  GUARD -- have target --> B
  B -. read .-> MEM
  B --> P
  P -- no --> RA2
  P -- yes --> C --> D --> E --> MUP
  MUP -- yes --> MADD -. append .-> MEM
  MUP -- no --> PG
  MADD --> PG
  PG --> G
  G --> H --> I
  I -. store output .-> MEM

  classDef start fill:#1e293b,stroke:#0f172a,color:#ffffff;
  classDef phase fill:#6366f1,stroke:#4338ca,color:#ffffff;
  classDef agent fill:#14b8a6,stroke:#0f766e,color:#ffffff;
  classDef decision fill:#f59e0b,stroke:#b45309,color:#1f2937;
  classDef memory fill:#64748b,stroke:#334155,color:#ffffff;
  classDef redirect fill:#ec4899,stroke:#9d174b,color:#ffffff;
```

---

## 4 · cover-letter-optimizer  ·  `career-forge:cf-optimize-cover-letter`

The cover-letter counterpart to resume-optimizer. Gap/emphasis analysis against the JD →
grill → tailored variant → render (1 page) → Targeted ATS gate. **No JD/company →
redirect to cover-letter-architect.**

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','lineColor':'#94a3b8'},'flowchart':{'curve':'basis'}}}%%
flowchart TD
  S(["career-forge:cf-optimize-cover-letter"]):::start
  MEM[(memory)]:::memory
  A[A · Intake JD · company<br/>existing letter?]:::phase
  GUARD{JD or target<br/>company?}:::decision
  CLA[cover-letter-architect<br/>write from profile]:::redirect
  B[B · Load base profile]:::phase
  C[C · Gap / emphasis analysis<br/>Addressed · Weak · Missing]:::phase
  D[D · Grill on gaps<br/>honesty stance]:::phase
  E[E · Build tailored variant<br/>base NOT overwritten]:::phase
  MUP{"Update memory? (Yes / No)"}:::decision
  MADD[Append new facts only]:::phase
  G[G · ghostwriter → typesetter<br/>verify 1 page]:::agent
  H[H · ats-reviewer<br/>Targeted vs JD]:::agent
  I[I · Persist single file<br/>slug-cover-letter-company]:::phase

  S --> A --> GUARD
  GUARD -- neither --> CLA
  GUARD -- have target --> B
  B -. read .-> MEM
  B --> C --> D --> E --> MUP
  MUP -- yes --> MADD -. append .-> MEM
  MUP -- no --> G
  MADD --> G
  G --> H --> I
  I -. store output .-> MEM

  classDef start fill:#1e293b,stroke:#0f172a,color:#ffffff;
  classDef phase fill:#6366f1,stroke:#4338ca,color:#ffffff;
  classDef agent fill:#14b8a6,stroke:#0f766e,color:#ffffff;
  classDef decision fill:#f59e0b,stroke:#b45309,color:#1f2937;
  classDef memory fill:#64748b,stroke:#334155,color:#ffffff;
  classDef redirect fill:#ec4899,stroke:#9d174b,color:#ffffff;
```

---

## 5 · ats-review  ·  `career-forge:cf-check-ats`

Score any resume or cover letter for ATS compatibility, optionally against a JD, then run
an analyze → fix → re-score loop. Context-free (no profile required).

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','lineColor':'#94a3b8'},'flowchart':{'curve':'basis'}}}%%
flowchart TD
  S(["career-forge:cf-check-ats"]):::start
  A[/Document<br/>PDF · DOCX · tex · text/]:::io
  JD{JD provided?}:::decision
  MODEG[General mode<br/>ATS readiness]:::phase
  MODET[Targeted mode<br/>+ keyword/role match]:::phase
  B[B · ats-reviewer agent<br/>parse · score 5 dims · 0–100]:::agent
  C[C · Present scorecard<br/>verdict · missing keywords]:::phase
  FIX{Apply fixes?}:::decision
  MECH[Mechanical fixes<br/>→ re-render]:::phase
  CONT[Content/keyword fixes<br/>confirm claim first]:::phase
  RES[Re-score]:::agent
  DONE([Done]):::start

  S --> A --> JD
  JD -- no --> MODEG --> B
  JD -- yes --> MODET --> B
  B --> C --> FIX
  FIX -- no --> DONE
  FIX -- yes --> MECH --> RES
  FIX -- yes --> CONT --> RES
  RES --> C

  classDef start fill:#1e293b,stroke:#0f172a,color:#ffffff;
  classDef io fill:#0ea5e9,stroke:#0369a1,color:#ffffff;
  classDef phase fill:#6366f1,stroke:#4338ca,color:#ffffff;
  classDef agent fill:#14b8a6,stroke:#0f766e,color:#ffffff;
  classDef decision fill:#f59e0b,stroke:#b45309,color:#1f2937;
```

---

## 6 · hiring-panel-reviewer  ·  `career-forge:cf-hiring-panel-review`

Review a resume or cover letter from a role-derived panel of hiring personas. Each
`panelist` returns Score / Good / Bad / Suggestions; accepted suggestions are grilled and
routed into the optimize (or architect) flow.

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','lineColor':'#94a3b8'},'flowchart':{'curve':'basis'}}}%%
flowchart TD
  S(["career-forge:cf-hiring-panel-review"]):::start
  A[/Resume or cover letter<br/>+ optional JD/]:::io
  B[B · Extract role & seniority]:::phase
  C[C · Derive panel<br/>3–5 personas from role]:::phase
  D[[D · panelist × N in parallel<br/>recruiter · manager · lead · exec]]:::agent
  E[E · Present reports + aggregate<br/>Score · Good · Bad · Suggestions]:::phase
  F0{Implement suggestions?}:::decision
  DONE([Reports stand]):::start
  F1{"Per suggestion — apply this one?"}:::decision
  G[Grill user for substance<br/>honesty stance]:::phase
  R{Target JD present?}:::decision
  OPT[resume-optimizer /<br/>cover-letter-optimizer]:::redirect
  ARC[resume-architect /<br/>cover-letter-architect]:::redirect
  RC[Re-convene panel<br/>confirm scores moved]:::phase

  S --> A --> B --> C --> D --> E --> F0
  F0 -- no --> DONE
  F0 -- yes --> F1
  F1 -- "no · next suggestion" --> F1
  F1 -- "none left" --> DONE
  F1 -- yes --> G --> R
  R -- yes --> OPT --> RC
  R -- no --> ARC --> RC

  classDef start fill:#1e293b,stroke:#0f172a,color:#ffffff;
  classDef io fill:#0ea5e9,stroke:#0369a1,color:#ffffff;
  classDef phase fill:#6366f1,stroke:#4338ca,color:#ffffff;
  classDef agent fill:#14b8a6,stroke:#0f766e,color:#ffffff;
  classDef decision fill:#f59e0b,stroke:#b45309,color:#1f2937;
  classDef redirect fill:#ec4899,stroke:#9d174b,color:#ffffff;
```

---

## 7 · recruiter-brief  ·  `career-forge:cf-save-brief`

Persist the user's job-search logistics — notice period, current/expected compensation,
reason for leaving, work authorization, location/remote preferences, and search targets.
All fields optional; stored locally; sensitive fields (comp, reason for leaving) are kept
disclose-only-with-consent for later recruiter replies. No rendering, no agents — just a
structured, optional intake into memory.

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','lineColor':'#94a3b8'},'flowchart':{'curve':'basis'}}}%%
flowchart TD
  S(["career-forge:cf-save-brief"]):::start
  MEM[(memory · recruiter-brief.md)]:::memory
  A[A · Load existing brief<br/>all optional · stored locally]:::phase
  B[/B · Collect sections<br/>situation · notice · reason · comp · work-auth · targets/]:::io
  C[C · Persist &amp; confirm<br/>saved vs. blank]:::phase

  S --> A
  A -. read .-> MEM
  A --> B --> C
  C -. write/update .-> MEM

  classDef start fill:#1e293b,stroke:#0f172a,color:#ffffff;
  classDef io fill:#0ea5e9,stroke:#0369a1,color:#ffffff;
  classDef phase fill:#6366f1,stroke:#4338ca,color:#ffffff;
  classDef memory fill:#64748b,stroke:#334155,color:#ffffff;
```

Pairs with **message-composer** (§8), which pulls from this brief when drafting recruiter
replies — surfacing comp and reason-for-leaving for the user to approve before use.

---

## 8 · message-composer  ·  `career-forge:cf-compose-message`

Draft an email or LinkedIn/WhatsApp message — a **Reply** to something received (answer
exactly what's asked, nothing more or less) or a **New** message from the user's context
(drafted, then reviewed for anything missing). Pulls facts from `profile.md` +
`recruiter-brief.md`, humanizes via ghostwriter, and returns the draft. **Never sends.**

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','lineColor':'#94a3b8'},'flowchart':{'curve':'basis'}}}%%
flowchart TD
  S(["career-forge:cf-compose-message"]):::start
  MEM[(memory · profile + recruiter-brief)]:::memory
  A[/A · Intake<br/>message to reply to, or new-message goal/]:::io
  CH{Mode & channel?}:::decision
  B[B · Load context from memory]:::phase
  RPL[C · Reply<br/>answer exactly what's asked]:::phase
  NEW[C · New draft<br/>+ review for gaps]:::phase
  ASK[/Ask user for missing facts<br/>comp only with consent/]:::io
  D[D · ghostwriter<br/>humanize for channel]:::agent
  E[/E · Present draft<br/>user sends it/]:::io

  S --> A --> CH
  CH -- reply --> B
  CH -- new --> B
  B -. read .-> MEM
  B -. missing fact .-> ASK
  B --> RPL --> D
  B --> NEW --> D
  D --> E

  classDef start fill:#1e293b,stroke:#0f172a,color:#ffffff;
  classDef io fill:#0ea5e9,stroke:#0369a1,color:#ffffff;
  classDef phase fill:#6366f1,stroke:#4338ca,color:#ffffff;
  classDef agent fill:#14b8a6,stroke:#0f766e,color:#ffffff;
  classDef decision fill:#f59e0b,stroke:#b45309,color:#1f2937;
  classDef memory fill:#64748b,stroke:#334155,color:#ffffff;
```

---

## 9 · voiceprint  ·  `career-forge:cf-capture-voice`

Profile how the user communicates — tone, rhythm, vocabulary depth, phrasing — by talking
with them (text or voice) or analyzing their real writing, then persist it so drafts sound
like them. The user is prompted to answer naturally and authentically.

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','lineColor':'#94a3b8'},'flowchart':{'curve':'basis'}}}%%
flowchart TD
  S(["career-forge:cf-capture-voice"]):::start
  MEM[(memory · voiceprint.md)]:::memory
  A[A · Honesty prompt<br/>be natural · text or voice]:::phase
  B[/B · Gather sample<br/>conversation or real writing/]:::io
  C[C · Analyze style dimensions<br/>tone · rhythm · vocabulary · tics]:::phase
  D{Sounds like you?}:::decision
  E[E · Persist voiceprint]:::phase

  S --> A --> B --> C --> D
  D -- correct it --> C
  D -- yes --> E
  E -. write/update .-> MEM

  classDef start fill:#1e293b,stroke:#0f172a,color:#ffffff;
  classDef io fill:#0ea5e9,stroke:#0369a1,color:#ffffff;
  classDef phase fill:#6366f1,stroke:#4338ca,color:#ffffff;
  classDef decision fill:#f59e0b,stroke:#b45309,color:#1f2937;
  classDef memory fill:#64748b,stroke:#334155,color:#ffffff;
```

---

## 10 · intro-script  ·  `career-forge:cf-write-intro`

Draft a spoken "tell me about yourself" tailored to the interview round — verbose and warm
for a screen, brief and precise for a technical round — in the user's own voice. Requires a
resume profile and a voiceprint (triggers those first if missing); recruiter brief is
optional.

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','lineColor':'#94a3b8'},'flowchart':{'curve':'basis'}}}%%
flowchart TD
  S(["career-forge:cf-write-intro"]):::start
  MEM[(memory · profile + voiceprint + recruiter-brief)]:::memory
  A[/A · Intake<br/>role + interview round/]:::io
  P1{Profile exists?}:::decision
  RA[resume-architect first]:::redirect
  P2{Voiceprint exists?}:::decision
  VP[voiceprint first]:::redirect
  C[C · Draft intro<br/>round-calibrated · in user's voice]:::phase
  D[/D · Script + delivery notes<br/>+ shorter or longer variant/]:::io

  S --> A --> P1
  P1 -- no --> RA --> P2
  P1 -- yes --> P2
  P2 -- no --> VP --> C
  P2 -- yes --> C
  MEM -. profile · voiceprint · brief .-> C
  C --> D

  classDef start fill:#1e293b,stroke:#0f172a,color:#ffffff;
  classDef io fill:#0ea5e9,stroke:#0369a1,color:#ffffff;
  classDef phase fill:#6366f1,stroke:#4338ca,color:#ffffff;
  classDef decision fill:#f59e0b,stroke:#b45309,color:#1f2937;
  classDef memory fill:#64748b,stroke:#334155,color:#ffffff;
  classDef redirect fill:#ec4899,stroke:#9d174b,color:#ffffff;
```

---

## 11 · question-answerer  ·  `career-forge:cf-answer`

Answer a set of questions the user was asked — an application form, a screening
questionnaire, an HR or referral form, a take-home written round. Each question is
classified and sourced from `profile.md` + `recruiter-brief.md`; only the gaps go back to
the user, in one batch. Sensitive, compliance, and voluntary-EEO questions are gated.
Answers are humanized and returned per question with a coverage table. **Never submits.**

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'ui-sans-serif, system-ui, sans-serif','lineColor':'#94a3b8'},'flowchart':{'curve':'basis'}}}%%
flowchart TD
  S(["career-forge:cf-answer"]):::start
  MEM[(memory · profile + recruiter-brief + voiceprint)]:::memory
  A[/A · Intake<br/>questions verbatim · surface · limits/]:::io
  RD{Really a message<br/>to reply to?}:::decision
  MC[message-composer]:::redirect
  B[B · Load context from memory]:::phase
  C[C · Classify &amp; source each Q<br/>Covered · Partial · Needs you]:::phase
  ASK[/Ask the gaps in ONE batch<br/>comp/compliance only from the user/]:::io
  EEO[/Voluntary EEO<br/>left for the user/]:::io
  D[D · Draft one answer per Q<br/>typed patterns · within limit]:::phase
  E[E · ghostwriter<br/>humanize · recheck word counts]:::agent
  F[/F · Structured response<br/>coverage · answers · open items/]:::io
  MUP{"New fact learned? Add to profile (Yes/No)"}:::decision
  MADD[Append new facts only<br/>additive]:::phase
  Z([User reviews and submits]):::start

  S --> A --> RD
  RD -- yes --> MC
  RD -- no --> B
  B -. read .-> MEM
  B --> C
  C -. gaps .-> ASK --> D
  C -. voluntary .-> EEO
  C --> D --> E --> F --> MUP
  MUP -- yes --> MADD -. append .-> MEM
  MUP -- no --> Z
  MADD --> Z

  classDef start fill:#1e293b,stroke:#0f172a,color:#ffffff;
  classDef io fill:#0ea5e9,stroke:#0369a1,color:#ffffff;
  classDef phase fill:#6366f1,stroke:#4338ca,color:#ffffff;
  classDef agent fill:#14b8a6,stroke:#0f766e,color:#ffffff;
  classDef decision fill:#f59e0b,stroke:#b45309,color:#1f2937;
  classDef memory fill:#64748b,stroke:#334155,color:#ffffff;
  classDef redirect fill:#ec4899,stroke:#9d174b,color:#ffffff;
```

Pairs with **message-composer** (§8): same memory, opposite output shape — §8 returns a
message to send, §11 returns answers to paste into fields.

---

## Cross-cutting rules (in every workflow)

- **Honesty stance** — the user decides what to claim; the plugin warns about interview
  risk and labels estimates, but never refuses or fabricates.
- **Render gate** — nothing compiles until the user gives an explicit go-ahead.
- **Base profile is canonical** — optimize flows write tailored variants to `outputs/` and
  only ever *append* new facts to `profile.md` (opt-in, additive), never rewrite it.
- **Shared render chain** — every generated document goes `ghostwriter → typesetter →
  ats-reviewer` before it's persisted.
