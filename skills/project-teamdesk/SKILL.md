---
name: project-teamdesk
description: Knowledge base for teamdesk.app. Use when Alex asks about this project, wants to make changes, debug issues, or understand how it works.
---

# TeamDesk — Project Knowledge

## What It Is
A **workforce resourcing/staffing SaaS** for consulting firms. Helps teams manage consultants, track availability, assign to projects, and handle recruitment. Think of it as an internal resource planning tool for professional services companies.

## Live URL
https://teamdesk.app

## Repo
`git@github.com:alexsaussier/TeamDesk.git` (internal package name: `resourcing-app`)

## Tech Stack
- **Framework:** Next.js (App Router, TypeScript)
- **Database:** MongoDB (`Resourcing-app-demo` db) via Mongoose
- **Auth:** NextAuth.js + MongoDB adapter
- **Storage:** AWS S3 (likely for CVs/documents)
- **Drag & Drop:** @hello-pangea/dnd (timeline/board views)
- **UI:** Radix UI (full suite), Tailwind CSS
- **Analytics:** PostHog (`lib/posthog.ts`)
- **Integrations:** SAP (`utils/sapIntegration.ts`) — mock/in-progress
- **Payments:** Likely Stripe (dev dependency pattern)
- **Deployment:** Vercel (`team-desk` project)

## Data Models
```
Organization   — top-level tenant (multi-org SaaS)
User           — org admin/user, NextAuth session
Consultant     — the people being managed (skills, level, assignments, picture)
Project        — client projects (skills needed, dates, team size)
Job            — open recruitment positions
```

## Key Routes
```
/                            — Marketing homepage
/dashboard                   — Main app entry
/dashboard/workforce         — Consultant list + profiles
/dashboard/workforce/[id]    — Individual consultant
/dashboard/workforce-timeline — Visual timeline view
/dashboard/projects          — Project list
/dashboard/project-analysis  — Project analytics
/dashboard/bench             — Bench (unassigned) consultants
/dashboard/financials        — Financial metrics
/dashboard/proposals         — Proposals management
/dashboard/settings          — Org settings
/request-demo                — Demo request form
/pricing                     — Pricing page
```

## Key Utilities
```
utils/utilizationMetrics.ts   — Consultant utilization calculations
utils/financialMetrics.ts     — Revenue/margin calculations
utils/consultantAvailability.ts — Availability logic
utils/sapIntegration.ts       — SAP sync (mock/planned)
```

## Current State (as of 2026-03-08)
- MongoDB: 8 users, 15 orgs, 31 projects, 74 consultants
- Zero growth this week — no active marketing push currently
- 0 Vercel deploys this week — stable, not actively developed
