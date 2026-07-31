---
description: Draft a "tell me about yourself" intro tailored to the role and interview round, in your own voice (career-forge).
argument-hint: "[target role · interview round: screening | technical | hiring-manager | behavioral | ...]"
---

Invoke the **intro-script** skill to draft the user's interview introduction.

User-provided input (may be empty): $ARGUMENTS

Follow the skill's pipeline:
1. Get the target role and the interview round from the input above (ask if the round
   isn't given — it drives the verbosity: verbose/warm for a screen, brief/precise for a
   technical round, etc.). Take the company/JD too if provided.
2. Ensure prerequisites in career-forge memory: `profile.md` (mandatory — run
   `resume-architect` if missing) and `voiceprint.md` (mandatory — run `voiceprint` first
   if missing, so the intro sounds like the user). Use `recruiter-brief.md` if present.
3. Draft the intro calibrated to the round and written in the user's voice, truthfully,
   using work history and (optionally) the recruiter brief.
4. Respond with the script, delivery notes (emphasis, pauses, duration), and a
   shorter/longer variant. Nothing is sent or rendered — it's a script to practice.
