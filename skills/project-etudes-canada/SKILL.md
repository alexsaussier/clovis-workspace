---
name: project-etudes-canada
description: Knowledge base for the etudes-canada.com project. Use when Alex asks about this project, wants to make changes, debug issues, or understand how it works.
---

# Etudes Canada — Project Knowledge

## What It Is
A Next.js marketing/content site for French-speaking students who want to study in Canada. Primary product is a **downloadable guide** (PDF). Revenue likely comes from guide sales and/or affiliate links.

## Live URL
https://etudes-canada.com

## Repo
`git@github.com:alexsaussier/Etudes-Canada.git`

## Tech Stack
- **Framework:** Next.js (App Router, TypeScript)
- **Styling:** Tailwind CSS + Radix UI components
- **Content:** MDX blog (gray-matter)
- **Email:** Nodemailer
- **Storage:** AWS S3 (guide PDF delivery)
- **Auth/Leads:** Google Sheets (`google-spreadsheet`) — likely for lead capture
- **AI:** Anthropic SDK (blog post generation)
- **Deployment:** Vercel (`etudes-canada` project)

## Key Files & Directories
```
app/
  page.tsx              — Homepage
  blog/page.tsx         — Blog listing
  blog/[slug]/page.tsx  — Blog post
  terms/, privacy/, cookies/ — Legal pages
components/
  hero-section.tsx
  download-section.tsx  — Guide download CTA
  chapters-section.tsx  — Guide preview
  testimonials-section.tsx
lib/
  mailer.ts             — Nodemailer email sending
  google-sheets.ts      — Lead capture to Google Sheets
  mdx.ts                — Blog post parsing
scripts/
  generate-blog-post.ts — AI blog generation (Anthropic)
```

## Architecture Notes
- Static/SSG site with some dynamic form submissions
- Blog posts stored as MDX files
- Guide delivery via AWS S3 presigned URLs
- Lead emails captured to Google Sheets
- Blog content partially AI-generated via Anthropic

## Known Issues (as of 2026-03-08)
- **Zero GSC impressions this week** — suspicious after 10 deploys. Check robots.txt and sitemap in GSC.

## Monetization
- Downloadable guide sales
- Affiliate links (in progress per Trello)
