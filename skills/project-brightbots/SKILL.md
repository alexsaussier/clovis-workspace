---
name: project-brightbots
description: Knowledge base for brightbots.io (automation agency). Use when Alex asks about this project, wants to make changes, debug issues, or understand how it works.
---

# BrightBots — Project Knowledge

## What It Is
An **AI automation agency** website for SMEs. BrightBots helps businesses discover and implement AI-powered automation solutions. The site features an interactive onboarding questionnaire that qualifies leads by business type, size, and pain points.

## Live URL
https://brightbots.io

## Repo
`git@github.com:alexsaussier/automation-agency.git`

## Tech Stack
- **Framework:** Next.js (App Router, TypeScript)
- **Styling:** Tailwind CSS
- **AI:** Anthropic SDK (likely for onboarding/proposal generation)
- **Content:** MDX blog (gray-matter + marked)
- **Email:** Nodemailer
- **Deployment:** Vercel (`automation-agency` project)

## Key Files & Directories
```
app/
  page.tsx              — Homepage with interactive questionnaire
  blog/page.tsx         — Blog listing
  blog/[slug]/page.tsx  — Blog post (MDX)
  about/page.tsx        — About page
  asics/page.tsx        — Asics client page (specific client case)
  terms/, privacy/      — Legal
components/
  OnboardingForm.tsx    — Interactive multi-step lead qualification form
  Navbar.tsx, Footer.tsx, Modal.tsx
lib/
  blog.ts               — MDX blog post loading
```

## Architecture Notes
- Primarily a **lead generation site** with an auto-advancing questionnaire
- 3-step onboarding: business type → size → pain points
- Blog content used for SEO / thought leadership
- Anthropic SDK likely used for generating tailored automation recommendations
- Has a specific Asics client page — suggests client case studies as a strategy

## SEO Status (as of 2026-03-08)
- 0 clicks, 22 impressions, avg position 30.1
- Ranking for niche terms at positions 72-95 — not yet competitive
- Blog strategy in place but content needs to be more targeted
- **Opportunity:** replace generic articles with client case studies + target less competitive long-tails

## Vercel Status (as of 2026-03-08)
- 13 deploys this week (active development), 2 failed (both old, latest is READY)
- Recent commit: adding `@anthropic-ai/sdk` to dependencies
