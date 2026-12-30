<p align="center">
  <img src="./assets/header.svg" alt="Hi, I'm Raja. Full-stack software engineer building SaaS products end to end." width="100%"/>
</p>

<p align="center">
  <a href="https://github.com/rajak73?tab=repositories"><img src="https://img.shields.io/badge/Projects-15%2B-8b5cf6?style=for-the-badge&logo=github&logoColor=white" alt="Projects"/></a>
  <img src="https://img.shields.io/badge/Problems_solved-1200%2B-3b82f6?style=for-the-badge&logo=codechef&logoColor=white" alt="Problems solved"/>
  <img src="https://img.shields.io/badge/Open_source_PRs-5_%C2%B7_2_merged-ec4899?style=for-the-badge&logo=git&logoColor=white" alt="Open-source PRs: 5, 2 merged"/>
</p>

<!-- CONTACT LINKS: add email, LinkedIn, resume, CodeChef and Codeforces badges here
     (same shields.io style as the badges above). Owner to supply the URLs. -->

## About me

- 💼 Associate Software Engineer at NxtWave, building full-stack web applications
- 🎓 B.Tech in Computer Science, NIT Patna (2026)
- 🛠️ I like owning a product from schema to release: auth, multi-tenancy, offline sync, tests and CI
- 🧠 I also evaluate and write benchmark tasks for AI models across coding, maths, physics and chemistry
- 🏆 1,200+ problems solved in competitive programming · CodeChef 1676 (3★) · Codeforces 1372
- 🧮 I write machine-checked proofs in Lean 4 with Mathlib
- 🤝 I contribute fixes to open-source projects like Weblate, WXT, Decap CMS and AlaSQL

## 🚀 Live products

| Product | What it does | Built with |
| --- | --- | --- |
| **[BharatSales AI](https://bharatsales-ai-web.vercel.app)** · [code](https://github.com/rajak73/bharatsales-ai) | Field-sales and distributor management SaaS for Indian businesses: orders, FEFO inventory, beat plans, attendance, collections and a live map, with an offline-first Android app and PWA | TypeScript · Express 5 · MongoDB · React 19 · Expo · Turborepo |
| **[Quiz World](https://majestic-praline-3d0121.netlify.app)** · [code](https://github.com/rajak73/quiz-app) | Free quiz app: study your own question banks, or create personal, group and public tests with join codes and a leaderboard | Node.js · Express · MongoDB · JWT · Vanilla JS · Jest |
| **[Savitri Saw Mill](https://savitrisawmill.lovable.app)** · [code](https://github.com/rajak73/savitrisawmill) | Website for a timber sawmill: products, services, gallery and an enquiry form | TanStack Start · React 19 · Tailwind CSS v4 · shadcn/ui |

## 🏗️ Featured build: BharatSales AI

A multi-tenant field-sales platform with three clients on one API. Reps keep working with no signal, and their changes sync when they're back online.

```mermaid
flowchart LR
  subgraph Clients
    W["Web dashboard<br/>React 19 + Vite"]
    P["Field PWA<br/>IndexedDB offline queue"]
    A["Android app<br/>Expo + SQLite offline queue"]
  end
  W --> C
  P --> C
  A --> C
  C["Shared API client<br/>JWT over HTTPS"] --> API
  API["Express 5 API · TypeScript<br/>auth → RBAC → audit → Zod"] --> DB[("MongoDB replica set<br/>transactions + GridFS")]
  API --> J["Scheduled jobs<br/>node-cron"]
```

- **Multi-tenant with five roles** and a sales hierarchy that limits each manager to their own team
- **Offline first:** the Android app and the PWA queue work locally and sync it back, with orders, dispatch and collections written in MongoDB transactions
- **Hardened request path:** helmet, an allow-listed CORS, a NoSQL-injection guard and rate limiting run before authentication, permission checks, audit logging and Zod validation
- **Monorepo:** pnpm and Turborepo, with shared packages for business rules, permissions, validation, i18n and the API client
- **Tested end to end:** Jest and Supertest against an in-memory MongoDB, Playwright for the browser, all in GitHub Actions

→ [Live app](https://bharatsales-ai-web.vercel.app) · [Code and full architecture notes](https://github.com/rajak73/bharatsales-ai)

## 🧠 Featured build: Guidance OS

A multi-tenant SaaS where an AI mentor runs live assignment-guidance sessions. A mentor describes the assignment and the job role once, and the platform schedules the session, invites students, answers their questions and writes the report.

```mermaid
flowchart LR
  M["Mentor / admin<br/>signed in"] --> G
  S["Student<br/>invite link"] --> G
  G["Next.js 16 app<br/>route guard + tenant checks"] --> L
  L["Domain modules<br/>AI mentor · voice · reminders · lifecycle"] --> DB[("PostgreSQL<br/>Prisma 7")]
  L --> AI["Claude API<br/>simulated fallback"]
  L --> V["Deepgram + ElevenLabs<br/>speech in and out"]
  CR["Cron call"] --> L
```

- **Tenant isolation in every route:** each record carries its organization, and every API route checks it against the signed-in user
- **Runs with zero paid keys:** Claude, email, SMS and meetings each switch from a simulated path to the real service once its key is set
- **Guarded spend:** the endpoints that cost money per call need a valid invite code or a sign-in, and are rate limited
- **Idempotent background work:** one cron call sends only the reminders not yet sent, then moves sessions from scheduled to live to completed and writes each report once
- **Built for an AI in the room:** LiveKit was picked over Meet or Zoom because it supports agents natively

→ [Code and full architecture notes](https://github.com/rajak73/AI_Assessment_Helper/blob/main/docs/ARCHITECTURE.md)

## 🧩 More projects

| Project | What it is | Built with |
| --- | --- | --- |
| [LeadOS](https://github.com/rajak73/LeadOS) | CRM with leads, a kanban deals pipeline, tasks, automation and AI lead scoring | Express 5 · Prisma · PostgreSQL · React 19 · Turborepo |
| [SkillMatch](https://github.com/rajak73/AI_FF) | Job and internship discovery with resume parsing and skill-fit matching, ingesting live jobs from public job boards | FastAPI · PostgreSQL + pgvector · Redis · Next.js |
| [Workforce Intelligence](https://github.com/rajak73/tracksheet) | Role-based worklog and analytics platform for university instructors, with AI daily summaries and about 90 integration tests | Next.js · Prisma · PostgreSQL · Vitest |
| [Lean Proofbook](https://github.com/rajak73/Welcome-in-SDE-world) | Discrete-maths proofs and verified list algorithms, every theorem checked by Lean | Lean 4 · Mathlib |
| [Luminous Studio](https://github.com/rajak73/luminous-studio) | Photography studio portfolio and booking site with an admin CMS | React · Express · MongoDB |
| [PrecisionRec](https://github.com/rajak73/Recommendation-System-with-Association-Rule-Mining-Contrastive-Learning) | Research notebook: association rules and contrastive item embeddings for next-item recommendation | Python · PyTorch · pandas |

## 🌍 Open-source contributions

- **Weblate** · [#23474](https://github.com/WeblateOrg/weblate/pull/23474) Track flag changes when adding an existing glossary term (merged ✅)
- **Weblate** · [#23502](https://github.com/WeblateOrg/weblate/pull/23502) Reject untranslatable and forbidden flags when adding a glossary term
- **WXT** · [#2814](https://github.com/wxt-dev/wxt/pull/2814) Watch several storage keys with one `storage.watch` call
- **Decap CMS** · [#8119](https://github.com/decaporg/decap-cms/pull/8119) Let widgets set a default value for new entries (merged ✅)
- **AlaSQL** · [#3218](https://github.com/AlaSQL/alasql/pull/3218) Fix `SHOW COLUMNS` and `ALTER TABLE` on IndexedDB tables

## 🧰 Tech I work with

<p align="center">
  <img src="https://skillicons.dev/icons?i=cpp,c,ts,js,python,nodejs,express,react,nextjs,tailwind&perline=10" alt="C++, C, TypeScript, JavaScript, Python, Node.js, Express, React, Next.js, Tailwind CSS"/>
  <br/>
  <img src="https://skillicons.dev/icons?i=postgres,mongodb,prisma,redis,fastapi,pytorch,docker,githubactions,linux,git&perline=10" alt="PostgreSQL, MongoDB, Prisma, Redis, FastAPI, PyTorch, Docker, GitHub Actions, Linux, Git"/>
</p>

<p align="center">Also: <code>Lean 4</code> · <code>Jest</code> · <code>Vitest</code> · <code>Playwright</code> · <code>Expo</code></p>

## 📊 GitHub at a glance

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/rajak73/rajak73/output/stats-dark.svg"/>
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/rajak73/rajak73/output/stats.svg"/>
    <img alt="Live GitHub stats: contributions, commits, pull requests, repositories and languages" src="https://raw.githubusercontent.com/rajak73/rajak73/output/stats.svg" width="100%"/>
  </picture>
</p>

<details>
<summary><b>🎮 Just for fun: contribution skyline and game of the day</b></summary>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/rajak73/rajak73/output/skyline-dark.svg"/>
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/rajak73/rajak73/output/skyline.svg"/>
    <img alt="My GitHub contributions as a 3D skyline" src="https://raw.githubusercontent.com/rajak73/rajak73/output/skyline.svg" width="100%"/>
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/rajak73/rajak73/output/game-of-the-day-label-dark.svg"/>
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/rajak73/rajak73/output/game-of-the-day-label.svg"/>
    <img alt="Today's game" src="https://raw.githubusercontent.com/rajak73/rajak73/output/game-of-the-day-label.svg"/>
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/rajak73/rajak73/output/game-of-the-day-dark.svg"/>
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/rajak73/rajak73/output/game-of-the-day.svg"/>
    <img alt="A game playing on my GitHub contribution graph" src="https://raw.githubusercontent.com/rajak73/rajak73/output/game-of-the-day.svg"/>
  </picture>
</p>

<p align="center"><sub>Sun 🐍 Snake · Mon 👻 Pac-Man · Tue 🧱 Breakout · Wed 🚀 Galaga · Thu 🫧 Puzzle Bobble · Fri 💣 Bomberman · Sat 💠 Minesweeper</sub></p>

</details>

<p align="center">💬 Open to collaborating on product and AI projects. Feel free to open an issue on any repo.</p>

<p align="center">
  <img src="./assets/footer.svg" alt="Thanks for stopping by" width="100%"/>
</p>
