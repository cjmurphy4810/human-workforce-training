# Human Workforce Consulting Portal — Design Spec

**Date:** 2026-06-26
**Status:** Approved
**Repo:** `cjmurphy4810/human-workforce-consulting` (new, to be created)
**Deploy:** Vercel → `consulting.thehumanworkforce.com` (GoDaddy CNAME)
**Phase:** 1 — Infrastructure and Content Engine

---

## Overview

A standalone Next.js 14 consulting portal that positions The Human Workforce as an executive AI implementation partner. The primary conversion goal is prospect → booked call. Existing deployed demos (EQMU, Layman's Spending Assessment, KEL, RTO, HWA) are the credibility proof; this site surfaces and frames them.

Integrated into thehumanworkforce.com as a new "Consulting" nav menu item pointing to `consulting.thehumanworkforce.com`. Same-tab navigation for brand continuity.

**Primary conversion path:** GoDaddy nav → landing page → demo catalog → "Start the Assessment" CTA → lead form (Phase 2).

---

## Architecture

### Stack

- **Framework:** Next.js 14, App Router, TypeScript
- **Styling:** Tailwind CSS with custom theme extension
- **Font:** Geist Sans via `geist` npm package (`import { GeistSans } from 'geist/font/sans'`)
- **Deployment:** Vercel
- **Domain:** `consulting.thehumanworkforce.com` (GoDaddy CNAME → Vercel)
- **Repo:** `cjmurphy4810/human-workforce-consulting`

### Route Structure

```
src/
  app/
    layout.tsx                    ← root layout (nav, footer)
    page.tsx                      ← landing page
    services/
      [slug]/
        page.tsx                  ← service detail (Phase 2)
    case-stories/
      [slug]/
        page.tsx                  ← case study detail (Phase 2)
    experts/
      [slug]/
        page.tsx                  ← expert bio detail (Phase 2)
    demos/
      page.tsx                    ← full demo catalog
    github/
      page.tsx                    ← SDK/repo showcase (Phase 2 content)
    pricing/
      page.tsx                    ← Valuemaxxing tiers (Phase 2 content)
    start/
      page.tsx                    ← lead form placeholder (Phase 2)
  components/
    DemoCard.tsx
    TrustBar.tsx
    ExpertCard.tsx
    SectionHeader.tsx
  content/
    demos.json
    experts.json
    services.json
    case_studies.json
  types/
    index.ts                      ← TypeScript interfaces for all schemas
```

---

## Content Engine

All content is static JSON in `/src/content/`. No database, no CMS. Pages read JSON at build time via standard `import` or `fs.readFileSync` in Server Components.

### `demos.json` schema

```ts
interface Demo {
  id: string;
  name: string;
  tagline: string;           // one-line problem solved
  description: string;       // 2-3 sentences for card body
  live_url: string;          // link to deployed app
  github_url: string;        // repo on cjmurphy4810
  tech_stack: string[];      // e.g. ["Python", "Streamlit", "Claude API"]
  status: "live" | "beta" | "coming_soon";
  category: string;          // e.g. "Risk", "Finance", "Workforce"
}
```

**Seed entries:** EQMU (Fly.io), Layman's Spending Assessment (Streamlit), KEL (Fly.io), RTO (Fly.io), Human Workforce Analytics (Streamlit).

### `experts.json` schema

```ts
interface Expert {
  id: string;
  name: string;
  title: string;
  bio: string;               // 2-3 sentences
  credentials: string[];     // e.g. ["AIGP", "15+ years HR tech"]
  photo_url: string;         // placeholder path in Phase 1
  linked_research_ids: string[];
  contact_email?: string;
}
```

**Seed entries:** CJ Murphy, Dr. Han Brandt, Zachary Djimas.

### `services.json` schema

```ts
interface Service {
  id: string;
  title: string;
  executive_problem_solved: string;
  technical_stack: string[];
  roi_metric: string;        // e.g. "40% reduction in manual review time"
  github_link?: string;
  slug: string;
}
```

**Seed entries:** 2–3 real services (AI Implementation Sprint, Workforce Risk Assessment, Agentic Workflow Design).

### `case_studies.json` schema

```ts
interface CaseStudy {
  id: string;
  client_name: string;       // can be anonymized ("Fortune 500 Insurer")
  industry: string;
  metric_delivered: string;  // e.g. "Reduced onboarding time by 60%"
  duration_weeks: number;
  slug: string;
}
```

**Seed entries:** 2–3 real or anonymized outcomes.

---

## Theme

Configured as Tailwind CSS theme extension in `tailwind.config.ts`:

```
Background:  slate-950  #0F172A
Card surface: slate-800  #1E293B
Border:       slate-700  #334155
Headline:     white      #FFFFFF
Body copy:    slate-400  #94A3B8
CTA button:   white bg, slate-950 text (filled)
              white outline (ghost variant)
```

Font: Geist Sans. Loaded via the `geist` npm package, applied to `<html>` in root layout.

---

## Components

### `SectionHeader`

Props: `eyebrow: string`, `headline: string`, `sub?: string`

Renders: small uppercase eyebrow in slate-400, large white headline (text-4xl/5xl), optional sub in slate-400. Used on every page section.

### `TrustBar`

Static horizontal strip of partner logos: **Appian · Anthropic · AWS · Clay**. No carousel in Phase 1. Logos rendered as text wordmarks with slate-600 color (understated, not distracting).

### `DemoCard`

Props: `demo: Demo`

Renders:
- Status badge (Live / Beta / Coming Soon)
- Demo name (white, semibold)
- Tagline (slate-400)
- Tech stack chips (slate-700 bg, slate-300 text)
- Two CTAs: "Open Demo →" (primary filled button, links to `live_url`) + GitHub icon link (links to `github_url`)

Card surface: slate-800 bg, slate-700 border, hover lifts with `shadow-lg transition`.

### `ExpertCard`

Props: `expert: Expert`

Renders: circular photo placeholder (slate-700 bg), name, title, credential chips, links to `/experts/[slug]`.

---

## Pages — Phase 1

### Landing Page (`/`)

Scroll sections in order:

1. **Nav** — logo wordmark left, links right: Demos (`/demos`) · Services (`/services`) · About (external link to `thehumanworkforce.com/about`) · "Book a Call" button (links to `/start`)
2. **Hero** — headline "From AI Opportunity to Operational Certainty", sub targeting CAIO / CRO / COO, single CTA "Start the Assessment →" linking to `/start`
3. **TrustBar** — Appian · Anthropic · AWS · Clay
4. **Demo Grid** — headline "Proof, Not Promises", 3-column grid of `DemoCard` components, "See All Demos →" link to `/demos`
5. **Experts Row** — headline "The Team", horizontal `ExpertCard` row for CJ Murphy, Dr. Han Brandt, Zachary Djimas
6. **Pricing Teaser** — headline "Valuemaxxing Subscriptions", three tier names with one-line descriptions, "See Full Pricing →" link to `/pricing`
7. **Footer** — logo, nav links, contact email, copyright

### `/demos` Page

Full-width demo catalog. All `DemoCard` entries. Filter bar at top: All · Risk · Finance · Workforce (category tags from `demos.json`). Filter is client-side with `useState`. No search in Phase 1.

### Dynamic Route Shells (Phase 1)

`/services/[slug]`, `/case-stories/[slug]`, `/experts/[slug]` — each renders a basic shell with the item's name and a "Full detail coming soon" message. Routes exist so no 404s if linked.

### `/start`, `/pricing`, `/github`

Placeholder pages in Phase 1: nav + footer + "Coming Soon" section. Routes exist.

---

## Phase 1 Deliverables (Definition of Done)

- [ ] `create-next-app` scaffold with TypeScript, Tailwind, App Router
- [ ] Tailwind config with custom Slate-950 theme + Geist font
- [ ] `/src/types/index.ts` with all four TypeScript interfaces
- [ ] `/src/content/*.json` with real seed data for all four schemas
- [ ] `SectionHeader`, `TrustBar`, `DemoCard`, `ExpertCard` components
- [ ] Root `layout.tsx` with nav and footer
- [ ] Landing page fully functional (hero through footer)
- [ ] `/demos` page with category filter
- [ ] All other routes scaffolded (shells, no 404s)
- [ ] Vercel project created, linked to `cjmurphy4810/human-workforce-consulting`
- [ ] `consulting.thehumanworkforce.com` CNAME configured in GoDaddy

---

## What's Deferred

- Multi-step lead form (`/start`) — CTA button exists, page is a placeholder
- `/pricing` Valuemaxxing tier detail and pricing table
- `/github` SDK showcase with live repo data
- Dynamic route full content for services, case stories, experts
- GitHub stars / last-commit API integration
- Video demo embeds
- Email capture / CRM integration
