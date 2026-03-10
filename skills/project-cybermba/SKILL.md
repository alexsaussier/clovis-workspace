---
name: project-cybermba
description: Knowledge base for cybermba.io (aka Benchmarked Learning). Use when Alex asks about this project, wants to make changes, debug issues, or understand how it works.
---

# CyberMBA / Benchmarked Learning — Project Knowledge

## What It Is
A **cybersecurity certification preparation platform** — think Duolingo for IT certs (CompTIA, AWS, etc.). Users learn through structured courses and practice questions. Also has a community (posts/replies), events, mentors/partners, and a KnowBe4 enterprise integration for B2B.

## Live URLs
- https://cybermba.io
- https://benchmarked-learning.vercel.app (Vercel alias)

## Repo
`git@github.com:alexsaussier/benchmarked-learning.git`

## Tech Stack
- **Framework:** Next.js (App Router, TypeScript/JavaScript mix)
- **Database:** MongoDB (`test` db) via Mongoose
- **Auth:** NextAuth.js (Google OAuth + email/password)
- **Payments:** Stripe (subscription/one-time)
- **AI:** OpenAI (question generation/content)
- **Enterprise:** SAML (samlify) + KnowBe4 API integration
- **Styling:** Tailwind CSS
- **Deployment:** Vercel (`benchmarked-learning` project)

## Data Models
```
User           — learner profile, goals, experience level
Certification  — cert catalog (106 entries: AWS, CompTIA, etc.)
Question       — practice questions per certification
N2KSession     — "Need to Know" practice session
UserProgress   — learning progress tracker
Post           — community posts
Partner        — individual mentors/advisors
PartnerCompany — B2B partner orgs (KnowBe4 integration)
PartnerEmployee — employees of partner companies
Event          — community events
```

## Key Routes
```
/                              — Homepage
/learn                         — Course catalog
/learn/[id]                    — Individual course
/practice                      — Practice mode
/practice/course/[id]/session  — Active practice session
/practice/results              — Session results
/dashboard                     — User dashboard
/profile                       — User profile
/onboarding                    — New user onboarding flow
/mentors-and-partners          — Partners/mentors page
/knowledge-hub                 — Content hub
/community/posts/[id]          — Community posts
/events                        — Events listing
/knowbe4-portal                — Enterprise KnowBe4 portal
/cyber-mba-course              — Flagship course page
/cv-review                     — CV review service
/stripe/success|cancel         — Payment callbacks
```

## Key Integrations
```
lib/knowbe4.ts   — KnowBe4 API integration (enterprise B2B)
lib/saml.ts      — SAML SSO for enterprise clients
lib/n2k.ts       — "Need to Know" practice session logic
lib/moderation.ts — Community content moderation
scripts/seed-n2k-certifications.ts — Seeds cert catalog
```

## Current State (as of 2026-03-08)
- MongoDB: 5 users, 106 certifications, 0 test results, 1 partner company
- 1 new user this week, 0 test results — onboarding friction suspected
- 0 Vercel deploys this week — stable
- KnowBe4 SAML integration in progress (Trello card exists)
- Stripe integration present — monetization active or planned

## Notes
- "Benchmarked" and "CyberMBA" seem to be dual-branding for the same product
- B2B angle (KnowBe4, SAML) suggests enterprise/corporate training as the growth path
