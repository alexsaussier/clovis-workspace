---
name: project-nervous-marlin
description: Knowledge base for nervousmarlin.com. Use when Alex asks about this project, wants to make changes, debug issues, or understand how it works.
---

# Nervous Marlin — Project Knowledge

## What It Is
A tourism/fishing charter website. Targets people looking for blue marlin fishing trips. Offers fishing packages, accommodation, and activities. Has a blog with SEO-optimised fishing content.

## Live URL
https://nervousmarlin.com

## Repo
`git@github.com:alexsaussier/nervous-marlin-website.git`

## Tech Stack
- **Framework:** Next.js (App Router, JavaScript — not TypeScript)
- **Styling:** Tailwind CSS + DaisyUI + styled-components
- **UI:** Headless UI, Embla Carousel, Radix Tabs
- **Email:** Nodemailer (contact/booking forms)
- **AI:** OpenAI GPT (blog/SEO content generation via `utils/gpt.js`)
- **Analytics:** Vercel Analytics
- **Deployment:** Vercel (`nervous-marlin-website` project)

## Key Files & Directories
```
app/
  page.js                   — Homepage
  fishing/page.js           — Fishing packages
  packages/page.js          — All packages
  accommodation/page.js     — Accommodation
  activities/[slug]/page.js — Individual activities
  blog/page.js              — Blog listing
  blog/[articleId]/page.js  — Blog post
  book-now/page.js          — Booking page
  location/page.js          — Location info
components/
  Hero.js, Navbar.js, Footer.js
  PhotoGallery.js, Carousel.js
  Tabs.js (packages/activities)
utils/
  gpt.js       — OpenAI content generation
  seo.js       — SEO metadata helpers
  images.js    — Image utilities
config.js      — Site-wide config (likely prices, package info)
```

## Architecture Notes
- Mostly static/SSG pages
- Blog content likely AI-generated via GPT
- Booking probably via external link or contact form (Nodemailer)
- No auth, no database — pure content/marketing site

## SEO Status (as of 2026-03-08)
- Impressions **up 386%** week-over-week (good momentum)
- Clicks **down 47%** — CTR only 0.2%, avg position 8.8
- Top performing page: `/blog/top-10-best-blue-marlin-fishing-locations-for-an-unforgettable-adventure`
- **Opportunity:** meta title/description rewrite on top blog post could significantly increase CTR
