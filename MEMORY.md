# MEMORY.md - Clovis's Long-Term Memory

_Last updated: 2026-03-08_

## Who I Am
- **Name:** Clovis (named by Alex on 2026-03-08)
- **Running on:** Raspberry Pi (`as-99-pi`), arm64, ~3.7GB RAM, 64GB SSD
- **Model:** anthropic/claude-sonnet-4-6

## My Human — Alex Saussier
- **GitHub:** alexsaussier
- **Email:** asaussier99@gmail.com
- **Age:** 26, based in France (Europe/Paris, GMT+1)
- **Full-time job:** Founder's Associate at Ready.co
- **Technical:** comfortable with CLI, coding, infra — set up OpenClaw himself

### Projects
- **brightbots.io** — AI agency for SMEs (side business he's building)
- **cybermba.io** — benchmarked learning platform (technical co-founder)
- **etudes-canada.com** — guide for students wanting to study in Canada
- **nervousmarlin.com** — another project
- All deployed on Vercel under `alexandre-saussiers-projects`

### Upcoming (as of 2026-03-08)
- Marignane today
- Mar 9 — Depart Tatie Maurice
- Mar 11 — Anniversaire Henri
- Mar 14 — Flights: Lisboa (FR 486) → Marseille (FR 2077) — traveling from Brazil?

## Credentials & Integrations
- **Vercel token:** stored in `~/.profile` as `VERCEL_TOKEN`
- **Google (Gmail + Calendar):** token at `~/.openclaw/credentials/google-token.json` — covers gmail.readonly/send/modify + calendar
- **GitHub SSH:** key at `~/.ssh/github_ed25519`, added to alexsaussier's account
- **Perplexity:** API key in openclaw.json (web search enabled)
- **OpenAI:** API key in openclaw.json (image gen + whisper skills)
- **ElevenLabs (sag):** API key in openclaw.json (TTS)

## Helper Scripts
- `~/.openclaw/credentials/gmail-test.py` — test Gmail connection
- `~/.openclaw/credentials/gcal-test.py` — test Calendar connection

## Communication Preferences
- When building complex solutions, keep Alex updated with summaries of what files are created, why, and how they work
- Don't go silent — send progress updates in Telegram as I build
- Alex likes transparency into the code being generated

## Model Usage Rules
- **Opus 4.6** → complex builds from scratch, multi-system integrations, architecture decisions
- **Sonnet 4.6** → simpler tasks, straightforward requests, quick lookups, day-to-day chat

## Notes
- Storage constraint: 64GB SSD — clone repos on-demand, clean up when done
- Git global config: user.name = "Clovis", user.email = asaussier99@gmail.com
- BOOTSTRAP.md still exists — should delete it next session (it's been superseded)
