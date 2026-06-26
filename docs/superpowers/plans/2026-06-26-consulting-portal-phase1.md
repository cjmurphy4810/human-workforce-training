# Consulting Portal Phase 1 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Scaffold and ship a Next.js 14 consulting portal at `consulting.thehumanworkforce.com` with real content, four reusable components, a functional landing page, and a filterable demo catalog.

**Architecture:** Standalone Next.js 14 App Router project with TypeScript and Tailwind CSS. All content lives in static JSON files under `src/content/` — no database or CMS. Pages are React Server Components that import JSON at build time; the only Client Component in Phase 1 is the `/demos` category filter.

**Tech Stack:** Next.js 14, TypeScript, Tailwind CSS, `geist` npm package, `lucide-react`, Vercel (deploy), GoDaddy (DNS CNAME)

## Global Constraints

- Node 18+, Next.js 14 (`next@14`), TypeScript strict mode
- App Router only — no `pages/` directory
- All source files under `src/`
- Tailwind class names only — no inline `style=` props
- No placeholder text ("Lorem ipsum", "TBD", "Coming soon" is fine only for shell page bodies)
- Background: `bg-slate-950` (`#0F172A`). Cards: `bg-slate-800`. Borders: `border-slate-700`. Body copy: `text-slate-400`. Headlines: `text-white`.
- Font: Geist Sans via `geist` package. `className={GeistSans.className}` on `<html>` in root layout.
- Repo to create: `cjmurphy4810/human-workforce-consulting` (public)
- Deploy target: Vercel, custom domain `consulting.thehumanworkforce.com`
- All external links open in same tab unless noted

---

## File Map

```
human-workforce-consulting/
  src/
    types/
      index.ts                    ← all TypeScript interfaces
    content/
      demos.json
      experts.json
      services.json
      case_studies.json
    components/
      SectionHeader.tsx           ← eyebrow + headline + optional sub
      TrustBar.tsx                ← static partner wordmarks row
      DemoCard.tsx                ← demo card with CTAs
      ExpertCard.tsx              ← expert card linking to /experts/[slug]
      Nav.tsx                     ← sticky nav with logo + links + CTA
      Footer.tsx                  ← logo + links + email + copyright
      DemoFilter.tsx              ← 'use client' category filter for /demos
    app/
      layout.tsx                  ← root layout: Geist font, Nav, Footer
      globals.css                 ← slate-950 base, resets
      page.tsx                    ← landing page (all sections)
      demos/
        page.tsx                  ← full catalog, passes data to DemoFilter
      services/
        page.tsx                  ← shell
        [slug]/
          page.tsx                ← shell
      case-stories/
        [slug]/
          page.tsx                ← shell
      experts/
        [slug]/
          page.tsx                ← shell
      start/
        page.tsx                  ← placeholder
      pricing/
        page.tsx                  ← placeholder
      github/
        page.tsx                  ← placeholder
  tailwind.config.ts
  next.config.ts
  package.json
```

---

### Task 1: Project Scaffold, Theme, and Font

**Files:**
- Create: entire project via `create-next-app`
- Modify: `tailwind.config.ts`
- Modify: `src/app/globals.css`
- Modify: `src/app/layout.tsx`

**Interfaces:**
- Produces: working `npm run dev` with slate-950 background and Geist font rendered in browser

- [ ] **Step 1: Scaffold the project**

Run from `~/VS Code Projects/` (or wherever you keep projects):

```bash
npx create-next-app@14 human-workforce-consulting \
  --typescript \
  --tailwind \
  --eslint \
  --app \
  --src-dir \
  --no-import-alias
```

When prompted for the router — select **App Router**. When asked about `import alias` — say **No**.

Expected output ends with: `Success! Created human-workforce-consulting`

- [ ] **Step 2: Install dependencies**

```bash
cd human-workforce-consulting
npm install geist lucide-react
```

Expected: `added N packages` with no errors.

- [ ] **Step 3: Replace `tailwind.config.ts`**

The default config only needs one change: adding a `fontFamily` extension. Open `tailwind.config.ts` and replace it entirely with:

```ts
import type { Config } from 'tailwindcss'

const config: Config = {
  content: [
    './src/pages/**/*.{js,ts,jsx,tsx,mdx}',
    './src/components/**/*.{js,ts,jsx,tsx,mdx}',
    './src/app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      fontFamily: {
        sans: ['var(--font-geist-sans)', 'system-ui', 'sans-serif'],
      },
    },
  },
  plugins: [],
}
export default config
```

Note: `slate-950` is already in Tailwind v3.3+, no custom color needed.

- [ ] **Step 4: Replace `src/app/globals.css`**

```css
@tailwind base;
@tailwind components;
@tailwind utilities;

*, *::before, *::after {
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
}

body {
  background-color: #0F172A;
  color: #ffffff;
  min-height: 100vh;
}
```

- [ ] **Step 5: Replace `src/app/layout.tsx` with Geist font wired up**

```tsx
import type { Metadata } from 'next'
import { GeistSans } from 'geist/font/sans'
import './globals.css'

export const metadata: Metadata = {
  title: 'The Human Workforce | Consulting',
  description: 'From AI Opportunity to Operational Certainty. Executive AI implementation partner.',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en" className={GeistSans.className}>
      <body>{children}</body>
    </html>
  )
}
```

- [ ] **Step 6: Verify scaffold**

```bash
npm run dev
```

Open `http://localhost:3000`. Confirm: dark background (`#0F172A`), Geist font rendering. The default Next.js home page will still be there — that's fine.

- [ ] **Step 7: Delete the default Next.js home page content**

Replace `src/app/page.tsx` with a minimal placeholder:

```tsx
export default function Home() {
  return (
    <main className="min-h-screen flex items-center justify-center">
      <p className="text-slate-400">Landing page coming in Task 6.</p>
    </main>
  )
}
```

- [ ] **Step 8: Type-check**

```bash
npx tsc --noEmit
```

Expected: no errors.

- [ ] **Step 9: Commit**

```bash
git init
git add .
git commit -m "feat: scaffold Next.js 14 with Tailwind, Geist font, slate-950 theme"
```

---

### Task 2: TypeScript Interfaces and Content JSON Files

**Files:**
- Create: `src/types/index.ts`
- Create: `src/content/demos.json`
- Create: `src/content/experts.json`
- Create: `src/content/services.json`
- Create: `src/content/case_studies.json`

**Interfaces:**
- Produces: `Demo`, `Expert`, `Service`, `CaseStudy` — imported by all components and pages

- [ ] **Step 1: Create `src/types/index.ts`**

```ts
export interface Demo {
  id: string
  name: string
  tagline: string
  description: string
  live_url: string
  github_url: string
  tech_stack: string[]
  status: 'live' | 'beta' | 'coming_soon'
  category: string
}

export interface Expert {
  id: string
  name: string
  title: string
  bio: string
  credentials: string[]
  photo_url: string
  linked_research_ids: string[]
  contact_email?: string
}

export interface Service {
  id: string
  title: string
  executive_problem_solved: string
  technical_stack: string[]
  roi_metric: string
  github_link?: string
  slug: string
}

export interface CaseStudy {
  id: string
  client_name: string
  industry: string
  metric_delivered: string
  duration_weeks: number
  slug: string
}
```

- [ ] **Step 2: Create `src/content/demos.json`**

Note: KEL and Layman's have no live public URL yet — `live_url` and `github_url` are set to their GitHub pages. Update when repos are published on `cjmurphy4810`.

```json
[
  {
    "id": "eqmu",
    "name": "Entitlement Quality Monitor",
    "tagline": "Stop overpaying for software your people don't use.",
    "description": "Connects to your identity provider, flags entitlement drift in real time, and surfaces remediation actions. Built on FastAPI and Appian. Production-tested for SaaS license recovery.",
    "live_url": "https://eqm-utility.fly.dev",
    "github_url": "https://github.com/cjmurphy4810/Entitlement-Quality-Monitor-Utility",
    "tech_stack": ["Python", "FastAPI", "Appian", "Fly.io"],
    "status": "live",
    "category": "Risk"
  },
  {
    "id": "rto",
    "name": "Resiliency Testing Orchestrator",
    "tagline": "Run a BCP test without calling a meeting.",
    "description": "OOR-first business continuity simulator. Define your recovery scope, run a scenario, and get a structured gap report — no consultant required. FastAPI backend with Streamlit UI.",
    "live_url": "https://rto-ui.fly.dev",
    "github_url": "https://github.com/cjmurphy4810/Resiliency-Testing-Orchestrator",
    "tech_stack": ["Python", "FastAPI", "Streamlit", "SQLite", "Fly.io"],
    "status": "live",
    "category": "Risk"
  },
  {
    "id": "hwa",
    "name": "Human Workforce Analytics",
    "tagline": "Your content strategy, driven by actual channel data.",
    "description": "Auto-refreshing YouTube analytics dashboard that pulls live metrics every 4 hours via GitHub Actions. Tracks views, watch time, subscriber growth, and top content — no manual exports.",
    "live_url": "https://human-workforce-analytics-t7y4scc8tntc5ufhoghaw7.streamlit.app",
    "github_url": "https://github.com/cjmurphy4810/human-workforce-analytics",
    "tech_stack": ["Python", "Streamlit", "GitHub Actions", "YouTube Data API"],
    "status": "live",
    "category": "Workforce"
  },
  {
    "id": "kel",
    "name": "Knowledge Evolution Layer",
    "tagline": "Track what your organization knows — before the gap becomes a liability.",
    "description": "Embeddings-based drift detection that surfaces how institutional knowledge diverges from team behavior over time. Routes queries across local and cloud LLMs based on sensitivity.",
    "live_url": "https://github.com/cjmurphy4810/knowledge-evolution-layer",
    "github_url": "https://github.com/cjmurphy4810/knowledge-evolution-layer",
    "tech_stack": ["Python", "SQLite", "LLM Routing", "Embeddings"],
    "status": "beta",
    "category": "Workforce"
  },
  {
    "id": "laymans",
    "name": "Layman's Spending Assessment",
    "tagline": "Plain-English answers to 'where is my money going?'",
    "description": "Local Streamlit app that ingests RocketMoney CSV exports and provides an AI-powered spending dashboard with Claude chat. Distributed as a zip — no cloud dependency, no data leaves your machine.",
    "live_url": "https://github.com/cjmurphy4810/laymans-spending-assessment",
    "github_url": "https://github.com/cjmurphy4810/laymans-spending-assessment",
    "tech_stack": ["Python", "Streamlit", "Claude API", "SQLite"],
    "status": "beta",
    "category": "Finance"
  }
]
```

- [ ] **Step 3: Create `src/content/experts.json`**

Update bios, credentials, and `contact_email` values with the team's actual details before launch.

```json
[
  {
    "id": "cj-murphy",
    "name": "CJ Murphy",
    "title": "Founder & Principal, The Human Workforce",
    "bio": "CJ Murphy is the author of The Agentic Insider and The Last Job You'll Ever Hate. He advises executive teams on building AI-augmented organizations that stay human-centered under pressure.",
    "credentials": ["Author", "Executive AI Advisor", "Workforce Transformation"],
    "photo_url": "/images/experts/cj-murphy.jpg",
    "linked_research_ids": [],
    "contact_email": "cj@thehumanworkforce.com"
  },
  {
    "id": "han-brandt",
    "name": "Dr. Han Brandt",
    "title": "Research Partner, The Human Workforce",
    "bio": "Dr. Han Brandt brings academic rigor to workforce AI research, with a focus on the human behavioral dimensions of automation adoption. He co-develops the firm's evidence base for client engagements.",
    "credentials": ["PhD", "AI Behavioral Research", "Organizational Psychology"],
    "photo_url": "/images/experts/han-brandt.jpg",
    "linked_research_ids": [],
    "contact_email": ""
  },
  {
    "id": "zachary-djimas",
    "name": "Zachary Djimas",
    "title": "Technical Lead, The Human Workforce",
    "bio": "Zachary Djimas architects and ships the AI-powered tools that back every Human Workforce engagement. He translates executive problems into production systems — from entitlement monitoring to resiliency testing.",
    "credentials": ["AI Implementation", "FastAPI", "Appian", "Next.js"],
    "photo_url": "/images/experts/zachary-djimas.jpg",
    "linked_research_ids": [],
    "contact_email": "zdjimas@gmail.com"
  }
]
```

- [ ] **Step 4: Create `src/content/services.json`**

```json
[
  {
    "id": "ai-implementation-sprint",
    "title": "AI Implementation Sprint",
    "executive_problem_solved": "Your board approved an AI initiative 6 months ago. Nothing has shipped. We take one defined process and deliver a working AI system in 6 weeks.",
    "technical_stack": ["Claude API", "FastAPI", "Appian", "Next.js"],
    "roi_metric": "Working production system in 6 weeks, not 6 months",
    "github_link": "",
    "slug": "ai-implementation-sprint"
  },
  {
    "id": "workforce-risk-assessment",
    "title": "Workforce Risk Assessment",
    "executive_problem_solved": "Before you automate, you need to know which roles, processes, and entitlements are actually at risk. We map your exposure before your auditor does.",
    "technical_stack": ["Entitlement Monitor", "CMDB Analysis", "Risk Scoring"],
    "roi_metric": "Risk report delivered in 2 weeks, actionable remediation list included",
    "github_link": "https://github.com/cjmurphy4810/Entitlement-Quality-Monitor-Utility",
    "slug": "workforce-risk-assessment"
  },
  {
    "id": "agentic-workflow-design",
    "title": "Agentic Workflow Design",
    "executive_problem_solved": "You want AI agents handling real work, not demos. We design multi-step agentic workflows with human checkpoints — built for auditability, not just automation.",
    "technical_stack": ["Claude API", "Multi-agent Orchestration", "Appian"],
    "roi_metric": "Documented workflow architecture + working prototype in 4 weeks",
    "github_link": "",
    "slug": "agentic-workflow-design"
  }
]
```

- [ ] **Step 5: Create `src/content/case_studies.json`**

```json
[
  {
    "id": "saas-entitlement-recovery",
    "client_name": "Regional Financial Services Firm",
    "industry": "Financial Services",
    "metric_delivered": "Identified 340+ unused software entitlements, projected $180K annual savings",
    "duration_weeks": 4,
    "slug": "saas-entitlement-recovery"
  },
  {
    "id": "bcp-automation",
    "client_name": "Multi-site Operations Company",
    "industry": "Operations",
    "metric_delivered": "Reduced BCP test planning time from 3 weeks to 2 days with automated scenario runner",
    "duration_weeks": 6,
    "slug": "bcp-automation"
  },
  {
    "id": "ai-governance-framework",
    "client_name": "Professional Services Organization",
    "industry": "Professional Services",
    "metric_delivered": "Delivered AI governance framework and staff training for 200-person workforce in 8 weeks",
    "duration_weeks": 8,
    "slug": "ai-governance-framework"
  }
]
```

- [ ] **Step 6: Type-check**

```bash
npx tsc --noEmit
```

Expected: no errors.

- [ ] **Step 7: Commit**

```bash
git add src/types/index.ts src/content/
git commit -m "feat: add TypeScript interfaces and seed content JSON files"
```

---

### Task 3: SectionHeader and TrustBar Components

**Files:**
- Create: `src/components/SectionHeader.tsx`
- Create: `src/components/TrustBar.tsx`

**Interfaces:**
- Consumes: nothing (pure presentational)
- Produces:
  - `SectionHeader({ eyebrow, headline, sub? })` — used by Tasks 6, 7
  - `TrustBar()` — used by Task 6

- [ ] **Step 1: Create `src/components/SectionHeader.tsx`**

```tsx
interface SectionHeaderProps {
  eyebrow: string
  headline: string
  sub?: string
}

export default function SectionHeader({ eyebrow, headline, sub }: SectionHeaderProps) {
  return (
    <div className="text-center max-w-3xl mx-auto">
      <p className="text-xs font-semibold uppercase tracking-widest text-slate-400 mb-3">
        {eyebrow}
      </p>
      <h2 className="text-4xl md:text-5xl font-bold text-white leading-tight mb-4">
        {headline}
      </h2>
      {sub && (
        <p className="text-lg text-slate-400 leading-relaxed">{sub}</p>
      )}
    </div>
  )
}
```

- [ ] **Step 2: Create `src/components/TrustBar.tsx`**

```tsx
const partners = ['Appian', 'Anthropic', 'AWS', 'Clay']

export default function TrustBar() {
  return (
    <div className="border-y border-slate-800 py-6">
      <div className="max-w-4xl mx-auto px-6 flex items-center justify-center gap-10 md:gap-16 flex-wrap">
        <p className="text-xs uppercase tracking-widest text-slate-600 w-full text-center md:w-auto">
          Built on
        </p>
        {partners.map((partner) => (
          <span
            key={partner}
            className="text-slate-500 font-semibold text-sm tracking-wide"
          >
            {partner}
          </span>
        ))}
      </div>
    </div>
  )
}
```

- [ ] **Step 3: Import and smoke-test in the placeholder home page**

Temporarily add both components to `src/app/page.tsx` to confirm they render without error:

```tsx
import SectionHeader from '@/components/SectionHeader'
import TrustBar from '@/components/TrustBar'

export default function Home() {
  return (
    <main className="min-h-screen p-12 space-y-12">
      <SectionHeader
        eyebrow="Test"
        headline="Components render correctly"
        sub="If you see this, TrustBar and SectionHeader work."
      />
      <TrustBar />
    </main>
  )
}
```

Run `npm run dev` and visit `http://localhost:3000`. Confirm: dark bg, eyebrow text, large headline, partner names in muted style.

- [ ] **Step 4: Type-check**

```bash
npx tsc --noEmit
```

Expected: no errors.

- [ ] **Step 5: Commit**

```bash
git add src/components/SectionHeader.tsx src/components/TrustBar.tsx src/app/page.tsx
git commit -m "feat: add SectionHeader and TrustBar components"
```

---

### Task 4: DemoCard and ExpertCard Components

**Files:**
- Create: `src/components/DemoCard.tsx`
- Create: `src/components/ExpertCard.tsx`

**Interfaces:**
- Consumes: `Demo` and `Expert` types from `src/types/index.ts`
- Produces:
  - `DemoCard({ demo: Demo })` — used by Tasks 6, 7
  - `ExpertCard({ expert: Expert })` — used by Task 6

- [ ] **Step 1: Create `src/components/DemoCard.tsx`**

```tsx
import { Github, ExternalLink } from 'lucide-react'
import type { Demo } from '@/types'

const statusConfig = {
  live: { label: 'Live', className: 'bg-emerald-950 text-emerald-400 border border-emerald-800' },
  beta: { label: 'Beta', className: 'bg-amber-950 text-amber-400 border border-amber-800' },
  coming_soon: { label: 'Coming Soon', className: 'bg-slate-800 text-slate-400 border border-slate-700' },
}

interface DemoCardProps {
  demo: Demo
}

export default function DemoCard({ demo }: DemoCardProps) {
  const badge = statusConfig[demo.status]

  return (
    <div className="flex flex-col bg-slate-800 border border-slate-700 rounded-xl p-6 hover:shadow-xl hover:border-slate-600 transition-all duration-200">
      <div className="flex items-start justify-between mb-3">
        <span className={`text-xs font-semibold px-2 py-1 rounded-full ${badge.className}`}>
          {badge.label}
        </span>
        <a
          href={demo.github_url}
          target="_blank"
          rel="noopener noreferrer"
          className="text-slate-500 hover:text-slate-300 transition-colors"
          aria-label={`View ${demo.name} on GitHub`}
        >
          <Github size={18} />
        </a>
      </div>

      <h3 className="text-white font-semibold text-lg mb-1">{demo.name}</h3>
      <p className="text-slate-400 text-sm mb-3">{demo.tagline}</p>
      <p className="text-slate-500 text-sm leading-relaxed mb-4 flex-1">{demo.description}</p>

      <div className="flex flex-wrap gap-2 mb-5">
        {demo.tech_stack.map((tech) => (
          <span
            key={tech}
            className="text-xs px-2 py-1 rounded bg-slate-700 text-slate-300"
          >
            {tech}
          </span>
        ))}
      </div>

      <a
        href={demo.live_url}
        target="_blank"
        rel="noopener noreferrer"
        className="flex items-center justify-center gap-2 w-full py-2.5 rounded-lg bg-white text-slate-950 text-sm font-semibold hover:bg-slate-100 transition-colors"
      >
        Open Demo
        <ExternalLink size={14} />
      </a>
    </div>
  )
}
```

- [ ] **Step 2: Create `src/components/ExpertCard.tsx`**

```tsx
import Link from 'next/link'
import type { Expert } from '@/types'

interface ExpertCardProps {
  expert: Expert
}

export default function ExpertCard({ expert }: ExpertCardProps) {
  return (
    <Link
      href={`/experts/${expert.id}`}
      className="flex flex-col items-center text-center p-6 bg-slate-800 border border-slate-700 rounded-xl hover:border-slate-600 hover:shadow-lg transition-all duration-200"
    >
      <div className="w-20 h-20 rounded-full bg-slate-700 flex items-center justify-center mb-4 text-2xl font-bold text-slate-400">
        {expert.name.charAt(0)}
      </div>
      <h3 className="text-white font-semibold mb-1">{expert.name}</h3>
      <p className="text-slate-400 text-sm mb-3">{expert.title}</p>
      <div className="flex flex-wrap justify-center gap-2">
        {expert.credentials.slice(0, 3).map((cred) => (
          <span
            key={cred}
            className="text-xs px-2 py-1 rounded bg-slate-700 text-slate-300"
          >
            {cred}
          </span>
        ))}
      </div>
    </Link>
  )
}
```

- [ ] **Step 3: Smoke-test in home page**

Update `src/app/page.tsx` to import and render one of each:

```tsx
import DemoCard from '@/components/DemoCard'
import ExpertCard from '@/components/ExpertCard'
import demosData from '@/content/demos.json'
import expertsData from '@/content/experts.json'
import type { Demo, Expert } from '@/types'

const demos = demosData as Demo[]
const experts = expertsData as Expert[]

export default function Home() {
  return (
    <main className="min-h-screen p-12 space-y-12">
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 max-w-5xl mx-auto">
        <DemoCard demo={demos[0]} />
      </div>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 max-w-5xl mx-auto">
        <ExpertCard expert={experts[0]} />
      </div>
    </main>
  )
}
```

Run `npm run dev`. Confirm: DemoCard renders with badge, tech chips, and "Open Demo" button. ExpertCard renders with initial avatar, name, title, and credential chips.

- [ ] **Step 4: Type-check**

```bash
npx tsc --noEmit
```

Expected: no errors.

- [ ] **Step 5: Commit**

```bash
git add src/components/DemoCard.tsx src/components/ExpertCard.tsx src/app/page.tsx
git commit -m "feat: add DemoCard and ExpertCard components"
```

---

### Task 5: Nav and Footer, Root Layout

**Files:**
- Create: `src/components/Nav.tsx`
- Create: `src/components/Footer.tsx`
- Modify: `src/app/layout.tsx`

**Interfaces:**
- Consumes: nothing (static)
- Produces: persistent chrome rendered on every page via root layout

- [ ] **Step 1: Create `src/components/Nav.tsx`**

```tsx
import Link from 'next/link'

export default function Nav() {
  return (
    <nav className="fixed top-0 left-0 right-0 z-50 bg-slate-950/90 backdrop-blur-sm border-b border-slate-800">
      <div className="max-w-6xl mx-auto px-6 h-16 flex items-center justify-between">
        <Link href="/" className="text-white font-semibold text-sm tracking-wide">
          The Human Workforce
          <span className="text-slate-500 font-normal"> | Consulting</span>
        </Link>

        <div className="flex items-center gap-8">
          <Link
            href="/demos"
            className="text-slate-400 hover:text-white text-sm transition-colors"
          >
            Demos
          </Link>
          <Link
            href="/services"
            className="text-slate-400 hover:text-white text-sm transition-colors"
          >
            Services
          </Link>
          <a
            href="https://thehumanworkforce.com/about"
            className="text-slate-400 hover:text-white text-sm transition-colors"
          >
            About
          </a>
          <Link
            href="/start"
            className="px-4 py-2 rounded-lg bg-white text-slate-950 text-sm font-semibold hover:bg-slate-100 transition-colors"
          >
            Book a Call
          </Link>
        </div>
      </div>
    </nav>
  )
}
```

- [ ] **Step 2: Create `src/components/Footer.tsx`**

```tsx
import Link from 'next/link'

export default function Footer() {
  return (
    <footer className="border-t border-slate-800 mt-24">
      <div className="max-w-6xl mx-auto px-6 py-12 flex flex-col md:flex-row items-center justify-between gap-6">
        <div>
          <p className="text-white font-semibold text-sm">The Human Workforce</p>
          <p className="text-slate-500 text-xs mt-1">
            © {new Date().getFullYear()} The Human Workforce. All rights reserved.
          </p>
        </div>

        <div className="flex items-center gap-8 text-sm text-slate-500">
          <Link href="/demos" className="hover:text-slate-300 transition-colors">Demos</Link>
          <Link href="/services" className="hover:text-slate-300 transition-colors">Services</Link>
          <Link href="/pricing" className="hover:text-slate-300 transition-colors">Pricing</Link>
          <a
            href="mailto:cj@thehumanworkforce.com"
            className="hover:text-slate-300 transition-colors"
          >
            Contact
          </a>
        </div>
      </div>
    </footer>
  )
}
```

- [ ] **Step 3: Update `src/app/layout.tsx` to include Nav and Footer**

```tsx
import type { Metadata } from 'next'
import { GeistSans } from 'geist/font/sans'
import Nav from '@/components/Nav'
import Footer from '@/components/Footer'
import './globals.css'

export const metadata: Metadata = {
  title: 'The Human Workforce | Consulting',
  description: 'From AI Opportunity to Operational Certainty. Executive AI implementation partner.',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en" className={GeistSans.className}>
      <body className="bg-slate-950 text-white">
        <Nav />
        <div className="pt-16">{children}</div>
        <Footer />
      </body>
    </html>
  )
}
```

- [ ] **Step 4: Verify layout**

```bash
npm run dev
```

Visit `http://localhost:3000`. Confirm: fixed nav at top with logo, links, and "Book a Call" button. Footer at bottom with links.

- [ ] **Step 5: Type-check**

```bash
npx tsc --noEmit
```

Expected: no errors.

- [ ] **Step 6: Commit**

```bash
git add src/components/Nav.tsx src/components/Footer.tsx src/app/layout.tsx
git commit -m "feat: add Nav and Footer, wire into root layout"
```

---

### Task 6: Landing Page

**Files:**
- Modify: `src/app/page.tsx`

**Interfaces:**
- Consumes: `Demo`, `Expert`, `Service` types; `DemoCard`, `ExpertCard`, `SectionHeader`, `TrustBar` components; all four JSON files
- Produces: fully functional landing page at `/`

- [ ] **Step 1: Replace `src/app/page.tsx` with the full landing page**

```tsx
import Link from 'next/link'
import { ArrowRight } from 'lucide-react'
import SectionHeader from '@/components/SectionHeader'
import TrustBar from '@/components/TrustBar'
import DemoCard from '@/components/DemoCard'
import ExpertCard from '@/components/ExpertCard'
import demosData from '@/content/demos.json'
import expertsData from '@/content/experts.json'
import servicesData from '@/content/services.json'
import type { Demo, Expert, Service } from '@/types'

const demos = (demosData as Demo[]).filter((d) => d.status === 'live').slice(0, 3)
const experts = expertsData as Expert[]
const services = servicesData as Service[]

const pricingTiers = [
  {
    name: 'Core',
    tagline: 'One defined process. One working AI system.',
    detail: 'Discovery → Build → Deploy in 6 weeks.',
  },
  {
    name: 'Advanced',
    tagline: 'Multi-process implementation with governance layer.',
    detail: 'Ongoing agentic workflow development + monthly review.',
  },
  {
    name: 'Advanced Plus',
    tagline: 'Embedded AI implementation partner.',
    detail: 'Dedicated capacity, quarterly strategy, full-stack delivery.',
  },
]

export default function Home() {
  return (
    <main>
      {/* Hero */}
      <section className="max-w-6xl mx-auto px-6 pt-24 pb-20 text-center">
        <p className="text-xs font-semibold uppercase tracking-widest text-slate-400 mb-6">
          Executive AI Implementation
        </p>
        <h1 className="text-5xl md:text-7xl font-bold text-white leading-tight mb-6">
          From AI Opportunity<br />to Operational Certainty
        </h1>
        <p className="text-lg md:text-xl text-slate-400 max-w-2xl mx-auto mb-10">
          For CAIOs, CROs, and COOs who need AI to deliver measurable outcomes —
          not more pilots.
        </p>
        <Link
          href="/start"
          className="inline-flex items-center gap-2 px-8 py-4 rounded-lg bg-white text-slate-950 font-semibold text-base hover:bg-slate-100 transition-colors"
        >
          Start the Assessment
          <ArrowRight size={18} />
        </Link>
      </section>

      {/* Trust Bar */}
      <TrustBar />

      {/* Demo Grid */}
      <section className="max-w-6xl mx-auto px-6 py-24">
        <SectionHeader
          eyebrow="Live Tools"
          headline="Proof, Not Promises"
          sub="Every engagement is backed by working software. These are the tools we've built and deployed."
        />
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-12">
          {demos.map((demo) => (
            <DemoCard key={demo.id} demo={demo} />
          ))}
        </div>
        <div className="text-center mt-10">
          <Link
            href="/demos"
            className="text-slate-400 hover:text-white text-sm transition-colors inline-flex items-center gap-1"
          >
            See all demos <ArrowRight size={14} />
          </Link>
        </div>
      </section>

      {/* Services */}
      <section className="border-y border-slate-800 py-24">
        <div className="max-w-6xl mx-auto px-6">
          <SectionHeader
            eyebrow="Services"
            headline="What We Build"
          />
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-12">
            {services.map((service) => (
              <div
                key={service.id}
                className="bg-slate-800 border border-slate-700 rounded-xl p-6"
              >
                <h3 className="text-white font-semibold mb-2">{service.title}</h3>
                <p className="text-slate-400 text-sm mb-4">{service.executive_problem_solved}</p>
                <p className="text-emerald-400 text-xs font-semibold">{service.roi_metric}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Experts */}
      <section className="max-w-6xl mx-auto px-6 py-24">
        <SectionHeader
          eyebrow="The Team"
          headline="Who You're Working With"
          sub="Practitioners, not theorists. Every engagement involves people who have shipped the work."
        />
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-12">
          {experts.map((expert) => (
            <ExpertCard key={expert.id} expert={expert} />
          ))}
        </div>
      </section>

      {/* Pricing Teaser */}
      <section className="border-y border-slate-800 py-24">
        <div className="max-w-6xl mx-auto px-6">
          <SectionHeader
            eyebrow="Pricing"
            headline="Valuemaxxing Subscriptions"
            sub="Outcome-based tiers. You pay for what ships, not for hours logged."
          />
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-12">
            {pricingTiers.map((tier) => (
              <div
                key={tier.name}
                className="bg-slate-800 border border-slate-700 rounded-xl p-6"
              >
                <h3 className="text-white font-bold text-xl mb-2">{tier.name}</h3>
                <p className="text-slate-300 text-sm mb-3">{tier.tagline}</p>
                <p className="text-slate-500 text-xs">{tier.detail}</p>
              </div>
            ))}
          </div>
          <div className="text-center mt-10">
            <Link
              href="/pricing"
              className="text-slate-400 hover:text-white text-sm transition-colors inline-flex items-center gap-1"
            >
              See full pricing <ArrowRight size={14} />
            </Link>
          </div>
        </div>
      </section>

      {/* Final CTA */}
      <section className="max-w-3xl mx-auto px-6 py-24 text-center">
        <h2 className="text-4xl font-bold text-white mb-4">
          Ready to move from strategy to system?
        </h2>
        <p className="text-slate-400 mb-8">
          Tell us your role, your existing stack, and what's stuck. We'll tell you what's possible in 6 weeks.
        </p>
        <Link
          href="/start"
          className="inline-flex items-center gap-2 px-8 py-4 rounded-lg bg-white text-slate-950 font-semibold hover:bg-slate-100 transition-colors"
        >
          Start the Assessment
          <ArrowRight size={18} />
        </Link>
      </section>
    </main>
  )
}
```

- [ ] **Step 2: Verify landing page**

```bash
npm run dev
```

Visit `http://localhost:3000` and scroll the full page. Confirm each section renders:
- Hero with headline and CTA button
- TrustBar with four partner names
- 3 DemoCards (live demos only) with badges, chips, and "Open Demo" buttons
- 3 service cards
- 3 ExpertCards with initials avatar
- 3 pricing tier cards
- Final CTA section

- [ ] **Step 3: Type-check and build**

```bash
npx tsc --noEmit && npm run build
```

Expected: no TypeScript errors, build succeeds with no errors.

- [ ] **Step 4: Commit**

```bash
git add src/app/page.tsx
git commit -m "feat: build full landing page with all sections"
```

---

### Task 7: /demos Page with Category Filter

**Files:**
- Create: `src/app/demos/page.tsx`
- Create: `src/components/DemoFilter.tsx`

**Interfaces:**
- Consumes: `Demo` type; `DemoCard`, `SectionHeader` components; `demos.json`
- Produces: `/demos` route — full catalog with client-side category filter

- [ ] **Step 1: Create `src/components/DemoFilter.tsx` (Client Component)**

This is the only `'use client'` component in Phase 1 — needed for `useState`.

```tsx
'use client'

import { useState } from 'react'
import DemoCard from '@/components/DemoCard'
import type { Demo } from '@/types'

interface DemoFilterProps {
  demos: Demo[]
  categories: string[]
}

export default function DemoFilter({ demos, categories }: DemoFilterProps) {
  const [active, setActive] = useState('All')

  const filtered = active === 'All'
    ? demos
    : demos.filter((d) => d.category === active)

  return (
    <div>
      <div className="flex flex-wrap gap-3 mb-10">
        {['All', ...categories].map((cat) => (
          <button
            key={cat}
            onClick={() => setActive(cat)}
            className={`px-4 py-2 rounded-full text-sm font-medium transition-colors ${
              active === cat
                ? 'bg-white text-slate-950'
                : 'bg-slate-800 text-slate-400 border border-slate-700 hover:border-slate-500 hover:text-slate-200'
            }`}
          >
            {cat}
          </button>
        ))}
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {filtered.map((demo) => (
          <DemoCard key={demo.id} demo={demo} />
        ))}
      </div>

      {filtered.length === 0 && (
        <p className="text-slate-500 text-center py-12">No demos in this category yet.</p>
      )}
    </div>
  )
}
```

- [ ] **Step 2: Create `src/app/demos/page.tsx` (Server Component)**

```tsx
import SectionHeader from '@/components/SectionHeader'
import DemoFilter from '@/components/DemoFilter'
import demosData from '@/content/demos.json'
import type { Demo } from '@/types'

const demos = demosData as Demo[]
const categories = [...new Set(demos.map((d) => d.category))].sort()

export const metadata = {
  title: 'Demos | The Human Workforce Consulting',
  description: 'Live AI tools built and deployed by The Human Workforce.',
}

export default function DemosPage() {
  return (
    <main className="max-w-6xl mx-auto px-6 py-24">
      <SectionHeader
        eyebrow="Live Tools"
        headline="The Demo Catalog"
        sub="Working software across risk, workforce, and finance. Every tool listed here is deployed and accessible."
      />
      <div className="mt-12">
        <DemoFilter demos={demos} categories={categories} />
      </div>
    </main>
  )
}
```

- [ ] **Step 3: Verify /demos page**

```bash
npm run dev
```

Visit `http://localhost:3000/demos`. Confirm:
- All 5 demos render in a grid
- Category filter buttons appear: All · Finance · Risk · Workforce
- Clicking "Risk" shows only EQMU and RTO
- Clicking "Finance" shows only Layman's
- Clicking "All" restores all demos

- [ ] **Step 4: Type-check and build**

```bash
npx tsc --noEmit && npm run build
```

Expected: no errors.

- [ ] **Step 5: Commit**

```bash
git add src/components/DemoFilter.tsx src/app/demos/page.tsx
git commit -m "feat: add /demos page with client-side category filter"
```

---

### Task 8: Shell Pages for Remaining Routes

**Files:**
- Create: `src/app/services/page.tsx`
- Create: `src/app/services/[slug]/page.tsx`
- Create: `src/app/case-stories/[slug]/page.tsx`
- Create: `src/app/experts/[slug]/page.tsx`
- Create: `src/app/start/page.tsx`
- Create: `src/app/pricing/page.tsx`
- Create: `src/app/github/page.tsx`

**Interfaces:**
- Produces: all routes return valid pages (no 404s), dynamic routes render the slug parameter

- [ ] **Step 1: Create `src/app/services/page.tsx`**

```tsx
import Link from 'next/link'
import SectionHeader from '@/components/SectionHeader'
import servicesData from '@/content/services.json'
import type { Service } from '@/types'

const services = servicesData as Service[]

export const metadata = {
  title: 'Services | The Human Workforce Consulting',
}

export default function ServicesPage() {
  return (
    <main className="max-w-6xl mx-auto px-6 py-24">
      <SectionHeader eyebrow="Services" headline="What We Build" />
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-12">
        {services.map((service) => (
          <Link
            key={service.id}
            href={`/services/${service.slug}`}
            className="bg-slate-800 border border-slate-700 rounded-xl p-6 hover:border-slate-600 transition-colors"
          >
            <h3 className="text-white font-semibold mb-2">{service.title}</h3>
            <p className="text-slate-400 text-sm mb-4">{service.executive_problem_solved}</p>
            <p className="text-emerald-400 text-xs font-semibold">{service.roi_metric}</p>
          </Link>
        ))}
      </div>
    </main>
  )
}
```

- [ ] **Step 2: Create `src/app/services/[slug]/page.tsx`**

```tsx
import servicesData from '@/content/services.json'
import type { Service } from '@/types'

const services = servicesData as Service[]

export function generateStaticParams() {
  return services.map((s) => ({ slug: s.slug }))
}

export default function ServicePage({ params }: { params: { slug: string } }) {
  const service = services.find((s) => s.slug === params.slug)

  if (!service) {
    return (
      <main className="max-w-3xl mx-auto px-6 py-24 text-center">
        <p className="text-slate-400">Service not found.</p>
      </main>
    )
  }

  return (
    <main className="max-w-3xl mx-auto px-6 py-24">
      <p className="text-xs font-semibold uppercase tracking-widest text-slate-400 mb-4">Service</p>
      <h1 className="text-4xl font-bold text-white mb-6">{service.title}</h1>
      <p className="text-slate-400 mb-8">{service.executive_problem_solved}</p>
      <p className="text-emerald-400 font-semibold">{service.roi_metric}</p>
      <p className="text-slate-600 text-sm mt-12">Full detail page coming in Phase 2.</p>
    </main>
  )
}
```

- [ ] **Step 3: Create `src/app/case-stories/[slug]/page.tsx`**

```tsx
import caseStudiesData from '@/content/case_studies.json'
import type { CaseStudy } from '@/types'

const caseStudies = caseStudiesData as CaseStudy[]

export function generateStaticParams() {
  return caseStudies.map((c) => ({ slug: c.slug }))
}

export default function CaseStoryPage({ params }: { params: { slug: string } }) {
  const study = caseStudies.find((c) => c.slug === params.slug)

  if (!study) {
    return (
      <main className="max-w-3xl mx-auto px-6 py-24 text-center">
        <p className="text-slate-400">Case story not found.</p>
      </main>
    )
  }

  return (
    <main className="max-w-3xl mx-auto px-6 py-24">
      <p className="text-xs font-semibold uppercase tracking-widest text-slate-400 mb-4">
        {study.industry}
      </p>
      <h1 className="text-4xl font-bold text-white mb-6">{study.client_name}</h1>
      <p className="text-emerald-400 font-semibold text-lg mb-4">{study.metric_delivered}</p>
      <p className="text-slate-400">Duration: {study.duration_weeks} weeks</p>
      <p className="text-slate-600 text-sm mt-12">Full case story coming in Phase 2.</p>
    </main>
  )
}
```

- [ ] **Step 4: Create `src/app/experts/[slug]/page.tsx`**

```tsx
import expertsData from '@/content/experts.json'
import type { Expert } from '@/types'

const experts = expertsData as Expert[]

export function generateStaticParams() {
  return experts.map((e) => ({ slug: e.id }))
}

export default function ExpertPage({ params }: { params: { slug: string } }) {
  const expert = experts.find((e) => e.id === params.slug)

  if (!expert) {
    return (
      <main className="max-w-3xl mx-auto px-6 py-24 text-center">
        <p className="text-slate-400">Expert not found.</p>
      </main>
    )
  }

  return (
    <main className="max-w-3xl mx-auto px-6 py-24">
      <div className="w-24 h-24 rounded-full bg-slate-700 flex items-center justify-center text-3xl font-bold text-slate-400 mb-6">
        {expert.name.charAt(0)}
      </div>
      <p className="text-xs font-semibold uppercase tracking-widest text-slate-400 mb-2">
        {expert.title}
      </p>
      <h1 className="text-4xl font-bold text-white mb-6">{expert.name}</h1>
      <p className="text-slate-400 leading-relaxed mb-6">{expert.bio}</p>
      <div className="flex flex-wrap gap-2">
        {expert.credentials.map((cred) => (
          <span key={cred} className="text-xs px-2 py-1 rounded bg-slate-800 text-slate-300 border border-slate-700">
            {cred}
          </span>
        ))}
      </div>
      <p className="text-slate-600 text-sm mt-12">Full profile coming in Phase 2.</p>
    </main>
  )
}
```

- [ ] **Step 5: Create placeholder pages for `/start`, `/pricing`, `/github`**

Create `src/app/start/page.tsx`:

```tsx
export const metadata = { title: 'Start | The Human Workforce Consulting' }

export default function StartPage() {
  return (
    <main className="max-w-2xl mx-auto px-6 py-24 text-center">
      <p className="text-xs font-semibold uppercase tracking-widest text-slate-400 mb-4">Assessment</p>
      <h1 className="text-4xl font-bold text-white mb-6">Start the Assessment</h1>
      <p className="text-slate-400 mb-4">
        The intake form is being built. In the meantime, reach out directly.
      </p>
      <a
        href="mailto:cj@thehumanworkforce.com"
        className="inline-block px-8 py-4 rounded-lg bg-white text-slate-950 font-semibold hover:bg-slate-100 transition-colors"
      >
        Email Us
      </a>
    </main>
  )
}
```

Create `src/app/pricing/page.tsx`:

```tsx
export const metadata = { title: 'Pricing | The Human Workforce Consulting' }

export default function PricingPage() {
  return (
    <main className="max-w-2xl mx-auto px-6 py-24 text-center">
      <p className="text-xs font-semibold uppercase tracking-widest text-slate-400 mb-4">Pricing</p>
      <h1 className="text-4xl font-bold text-white mb-6">Valuemaxxing Subscriptions</h1>
      <p className="text-slate-400">Full pricing detail coming soon.</p>
    </main>
  )
}
```

Create `src/app/github/page.tsx`:

```tsx
export const metadata = { title: 'GitHub | The Human Workforce Consulting' }

export default function GithubPage() {
  return (
    <main className="max-w-2xl mx-auto px-6 py-24 text-center">
      <p className="text-xs font-semibold uppercase tracking-widest text-slate-400 mb-4">Open Source</p>
      <h1 className="text-4xl font-bold text-white mb-6">SDK Showcase</h1>
      <p className="text-slate-400">Repository showcase coming soon.</p>
    </main>
  )
}
```

- [ ] **Step 6: Type-check and full build**

```bash
npx tsc --noEmit && npm run build
```

Expected: no errors, all routes compile. Build output should list routes including all dynamic slugs.

- [ ] **Step 7: Verify routes manually**

```bash
npm run dev
```

Visit each route and confirm no 404s:
- `http://localhost:3000/services`
- `http://localhost:3000/services/ai-implementation-sprint`
- `http://localhost:3000/case-stories/saas-entitlement-recovery`
- `http://localhost:3000/experts/zachary-djimas`
- `http://localhost:3000/start`
- `http://localhost:3000/pricing`
- `http://localhost:3000/github`

- [ ] **Step 8: Commit**

```bash
git add src/app/
git commit -m "feat: add shell pages for all routes — no 404s"
```

---

### Task 9: GitHub Repo, Vercel Deploy, DNS

**Files:** None (infrastructure configuration)

**Interfaces:**
- Produces: live site at `consulting.thehumanworkforce.com`

- [ ] **Step 1: Create the GitHub repo**

On `github.com`, sign in as `cjmurphy4810`. Create a new **public** repo named `human-workforce-consulting`. Do not initialize with README.

- [ ] **Step 2: Push local code to GitHub**

From the project root:

```bash
git remote add origin https://github.com/cjmurphy4810/human-workforce-consulting.git
git branch -M main
git push -u origin main
```

- [ ] **Step 3: Create Vercel project**

1. Go to `vercel.com`, sign in (use the account linked to `cjmurphy4810` or create one)
2. Click **Add New Project**
3. Import `cjmurphy4810/human-workforce-consulting` from GitHub
4. Framework: **Next.js** (auto-detected)
5. Root directory: `.` (default)
6. Click **Deploy**

Wait for the first deploy to complete. Vercel will give you a `.vercel.app` URL — open it and confirm the site renders.

- [ ] **Step 4: Add custom domain in Vercel**

In Vercel project settings → **Domains** → Add `consulting.thehumanworkforce.com`.

Vercel will show you a CNAME record to add. It will look like:
```
Name:  consulting
Type:  CNAME
Value: cname.vercel-dns.com
```

- [ ] **Step 5: Add CNAME in GoDaddy**

1. Log into GoDaddy → DNS for `thehumanworkforce.com`
2. Add a new DNS record:
   - Type: **CNAME**
   - Name: `consulting`
   - Value: `cname.vercel-dns.com` (use whatever Vercel gave you in Step 4)
   - TTL: 1 hour
3. Save

DNS propagation takes 5–30 minutes.

- [ ] **Step 6: Verify custom domain**

After propagation, visit `https://consulting.thehumanworkforce.com`. Confirm:
- HTTPS works (Vercel provisions the cert automatically)
- Landing page renders with Nav, hero, demo cards, expert cards, and footer
- `/demos` filter works
- All nav links are functional

- [ ] **Step 7: Add GoDaddy nav link**

In the GoDaddy website builder, add a new nav menu item:
- Label: **Consulting**
- URL: `https://consulting.thehumanworkforce.com`
- Open in: **same tab**

---

## Definition of Done

All of the following must be true before Phase 1 is complete:

- [ ] `npm run build` succeeds with no errors
- [ ] `npx tsc --noEmit` reports no TypeScript errors
- [ ] Landing page renders all 7 sections end-to-end
- [ ] `/demos` category filter correctly filters by Risk, Finance, Workforce
- [ ] No route returns a 404 (all 9 routes accessible)
- [ ] Live at `https://consulting.thehumanworkforce.com`
- [ ] GoDaddy "Consulting" nav menu item links to the live site
