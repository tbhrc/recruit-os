# Open-Source ATS Research

## Bottom line

Yes — we do **not** need to build everything from scratch.

But we also should **not** blindly adopt the first open-source ATS we find.

For Recruit-OS, the real question is not "is there open-source ATS software?" The question is:

**Which existing systems are good enough to steal time from, and which are solid enough to become an actual base layer?**

Given the Recruit-OS direction already defined in this repo:
- OpenClaw-native orchestration
- owned database and workflow truth
- owned candidate portal as the long-term front door
- gradual transition away from Manatal
- human approvals for sensitive actions

…the best fit is probably **not** a classic monolithic ATS that becomes the permanent core.

More likely:
1. **reuse an open-source ATS or recruiting app for patterns/components/workflows**, or
2. **adopt one as a temporary accelerator**, while keeping our real source of truth in our own Postgres-backed architecture.

---

## Evaluation criteria for Recruit-OS

I used these criteria to assess each option:

1. **ATS depth** — jobs, applicants, stages, notes, hiring pipeline, forms, career site
2. **Self-hosting quality** — real install path, repo quality, active maintenance
3. **Modernity** — current stack, maintainability, security posture, architecture sanity
4. **Extensibility** — can we add our own workflow logic, AI services, and OpenClaw agent layer?
5. **Data ownership** — can we control schema/data exports and avoid lock-in?
6. **Portal suitability** — can it support or inspire an owned jobs/apply portal?
7. **Recruit-OS fit** — does it fit our long-term architecture, or is it just a useful reference?

---

## Shortlist summary

### Best candidates to study seriously

1. **Reqcore** — strongest modern open-source ATS candidate
2. **Vidur** — promising modern recruiting platform with plugin/career-site thinking
3. **OpenCATS** — old but real ATS with deep recruiting DNA
4. **EazyRecruit** — broad recruiting workflow coverage, but older architecture
5. **SpotAxis** — multi-tenant ATS ideas worth studying, but old stack
6. **OpenTalent** — practical recruiter-built ATS, lightweight and hackable

### Useful as partial base / reference system

7. **Plutomi** — strong workflow/applicant automation ideas, more applicant platform than classic ATS
8. **pyoupyou** — recruitment management software, useful but less obviously productized
9. **ERPNext** — not ATS-first, but has HR/recruitment modules and enterprise structure
10. **Odoo** — broad business suite with recruitment app; useful patterns, but heavy and opinionated
11. **OrangeHRM** — HRM-first, recruiting included, less ideal as our core ATS
12. **Frappe HRMS** — HR suite with hiring-related functionality, but not an ATS-native foundation

### Not recommended as the primary foundation

13. **ats-opensource** — more of a starter project/template than a production-ready base
14. **AdaptNXT Recruitment OS** — interesting concept page, but not a confirmed reusable OSS repo from this research pass

---

## Deep review of at least 10 open-source ATS options

## 1) Reqcore
**Repo:** <https://github.com/reqcore-inc/reqcore>

### What it is
A lightweight, self-hosted, open-source ATS built specifically as an ATS, not a generic ERP/HR suite pretending to be one.

### Confirmed signals
From the repo/material reviewed:
- self-hosted
- open-source ATS positioning
- public job board
- pipeline / Kanban
- custom application forms
- document storage via MinIO
- multi-tenant org support
- PostgreSQL
- modern stack: Nuxt 4 / Vue 3 / Drizzle / Better Auth / MinIO
- active development in 2026

### Why it matters
This is the cleanest match to what we actually need if we want a modern open-source ATS base instead of reviving something ancient.

### Strengths
- modern stack
- clearly ATS-focused
- public jobs/apply flow already in scope
- custom forms matter a lot for owned candidate intake
- Postgres-based, easier to align with Recruit-OS direction
- clean self-host story via Docker
- good candidate for code reuse or selective adoption

### Weaknesses
- early release
- roadmap still in motion
- not obviously built for complex agency workflows yet
- likely needs major customization for Talent Bridge scale and operating model

### Recruit-OS verdict
**Top-tier candidate.**
If we want to start from an existing codebase instead of greenfield, this is one of the best options to evaluate first.

---

## 2) OpenCATS
**Repo:** <https://github.com/opencats/OpenCATS>
**Site:** <https://opencats.org>

### What it is
Probably the best-known legacy open-source ATS. It is a real ATS, not a side module.

### Confirmed signals
- explicit applicant tracking system
- long-standing ATS product
- recruiting workflow focus
- PHP-based maintained codebase
- still visible in GitHub topic results and ecosystem awareness

### Strengths
- real ATS DNA
- understands recruiting concepts well
- likely has many of the classic ATS objects/processes we need
- useful to mine for data model ideas and recruiter workflows

### Weaknesses
- old architecture
- old UX assumptions
- likely painful to modernize into an OpenClaw-native stack
- weaker foundation for owned modern portal experience

### Recruit-OS verdict
**Study deeply, but probably don’t adopt as the long-term base.**
Very useful for learning what mature ATS workflows look like. Weak fit as the permanent platform.

---

## 3) Vidur
**Repo:** <https://github.com/profilecity/vidur>

### What it is
A modern open-source recruiting platform aiming to support career sites, candidate shortlisting, recruiting workflows, and plugins.

### Confirmed signals
- open-source recruiting software
- host career sites
- candidate shortlisting
- recruiting workflows
- plugin-oriented approach
- PostgreSQL
- Docker setup
- early-stage warning from maintainers

### Strengths
- modern mindset
- career-site-first thinking fits our “own the front door” strategy
- plugin approach aligns well with future agent/tool integrations
- more forward-looking than legacy ATS products

### Weaknesses
- explicitly early stage
- maintainers do not currently recommend hosting for production
- authentication/profile re-org still pending

### Recruit-OS verdict
**Excellent architecture/reference study; risky production base today.**
Very worth studying for portal, plugin, and extensibility ideas.

---

## 4) SpotAxis
**Repo:** <https://github.com/Assystant/SpotAxis>

### What it is
An MIT-licensed open-source ATS aimed at end users and SaaS operators.

### Confirmed signals
- job posting and templates
- branded career websites
- resume parsing
- custom application forms
- collaborative hiring
- custom hiring pipelines
- multi-org / super admin ideas

### Strengths
- surprisingly complete ATS feature list
- branded career websites are directly relevant
- custom forms and pipeline support matter
- multi-tenant concepts could be useful

### Weaknesses
- Python 2.7 / Django 1.9.5 era stack
- serious maintenance/security concerns due to old dependencies
- adoption likely means partial rewrite anyway

### Recruit-OS verdict
**Good idea source, bad modern foundation.**
Steal concepts, not the stack.

---

## 5) OpenTalent
**Repo:** <https://github.com/cptr13/OpenTalent>

### What it is
A simple self-hosted ATS built by a recruiter for solo recruiters and small firms.

### Confirmed signals
- candidates, clients, contacts, jobs
- outreach logging
- notes/activity
- attachments/resume text
- SMTP email
- KPI dashboard
- MIT license
- PHP + MySQL
- explicitly lightweight and self-hosted

### Strengths
- built by a real recruiter with actual workflow pain
- agency-friendly objects: candidates, clients, contacts, jobs
- practical and straightforward
- useful reference for recruiter UX and minimal viable ATS scope

### Weaknesses
- security posture openly minimal
- setup/docs are still light
- likely better for small teams than high-scale operations
- not obviously built for extensible automation architecture

### Recruit-OS verdict
**Useful reference and maybe a rapid prototype base, but not the strongest long-term core.**

---

## 6) EazyRecruit
**Docs:** <https://yogeshrawal2.github.io/Eazyrecruit-docs/>

### What it is
An AI-enabled open-source recruitment software platform covering job listing, applicant tracking, interview scheduling, ratings, and broader hiring lifecycle operations.

### Confirmed signals
- job posting and applications
- applicant tracking
- interview scheduling
- interview ratings
- resume parser
- email parser
- public APIs
- job portal
- admin web app
- Mongo, Redis, Elastic, Angular, Express

### Strengths
- broad workflow coverage
- closer to a full recruiting platform than a toy ATS
- includes job portal and pipeline concepts
- useful if we want to inspect end-to-end recruiting module design

### Weaknesses
- stack feels heavier/older than the newest candidates
- unclear current momentum versus newer projects
- “AI-enabled” is not the same thing as solid modern agent architecture

### Recruit-OS verdict
**Good source of feature ideas and flows. Possible accelerator, but not obviously the best modern foundation.**

---

## 7) Plutomi
**Repo:** <https://github.com/plutomi/plutomi>

### What it is
A multi-tenant applicant management platform built for highly customizable staged workflows and large-scale automation.

### Confirmed signals
- customizable stages
- rules and automated workflows
- multi-tenant ATS/applicant management
- Rust + Remix architecture
- MySQL + Kafka + OpenSearch + ClickHouse + R2
- designed for scale

### Strengths
- very serious workflow thinking
- strong architecture documentation
- customizable process stages are relevant
- useful reference for event-driven application management

### Weaknesses
- heavier than we need for v1
- not classic recruiter ATS UX first
- infrastructure complexity is high
- could be overkill for initial Recruit-OS phase

### Recruit-OS verdict
**Strong architecture reference. Probably too complex as our first production base.**

---

## 8) pyoupyou
**Repo:** <https://github.com/enioka-Haute-Couture/pyoupyou>

### What it is
Recruitment management software under AGPL.

### Confirmed signals
- explicit recruitment management software positioning
- Python/Django stack
- production/dev setup paths documented
- AGPL licensing

### Strengths
- real recruiting software, not fake ATS marketing
- modern-enough Python runtime in current repo
- potentially good to inspect for data model and process flows

### Weaknesses
- less visible ecosystem/mindshare than top candidates
- less obviously optimized around owned candidate portal strategy
- AGPL may or may not match commercialization plans

### Recruit-OS verdict
**Worth scanning, but not top-3.**
Useful as a secondary reference.

---

## 9) ERPNext
**Repo:** <https://github.com/frappe/erpnext>

### What it is
A broad open-source ERP, not an ATS-first product. It includes HR/recruitment-related modules.

### Confirmed signals
- mature open-source ERP
- Frappe-based
- broad enterprise foundation
- deployable via Docker/bench
- often used as a base for business process customization

### Strengths
- large ecosystem
- mature platform capabilities
- strong customization framework
- could support recruitment workflows if treated as business process tooling

### Weaknesses
- not ATS-native
- too broad and heavy for the specific Recruit-OS mission
- risk of bending an ERP into a recruiter product
- portal UX likely requires substantial custom work

### Recruit-OS verdict
**Possible enterprise platform, weak ATS-first fit.**
Use only if we intentionally want a full ERP backbone, which currently we do not.

---

## 10) Odoo Recruitment
**Repo:** <https://github.com/Odoo/odoo>

### What it is
A giant open-source business app suite with recruitment as one app/module among many.

### Confirmed signals
- recruitment app exists within Odoo ecosystem
- broad CRM/HR/business suite orientation
- large open-source codebase and ecosystem

### Strengths
- mature platform
- polished business app patterns
- recruitment module exists
- lots of integrators and implementation knowledge out there

### Weaknesses
- very opinionated framework/ecosystem
- likely drags in far more than we need
- not ideal if our end-state is OpenClaw-native orchestration plus owned Postgres domain model
- adoption risk: we become “an Odoo shop” instead of building Recruit-OS

### Recruit-OS verdict
**Useful benchmark, not preferred foundation.**

---

## 11) OrangeHRM
**Repo:** <https://github.com/OrangeHRM/orangehrm>

### What it is
A comprehensive open-source HRM platform with hiring/recruitment capabilities.

### Confirmed signals
- open-source HRM
- broad HR operations coverage
- established product footprint

### Strengths
- mature HR domain coverage
- likely includes recruitment workflows and employee lifecycle handoff
- enterprise familiarity

### Weaknesses
- HRM-first, not recruiter/agency-first
- wrong center of gravity for what we’re building
- candidate portal and agency operating model likely need major customization

### Recruit-OS verdict
**Not a strong primary fit. Better as a comparison point than a foundation.**

---

## 12) Frappe HRMS
**Repo:** <https://github.com/frappe/hrms>

### What it is
An open-source HR/payroll suite on Frappe, with hiring-related modules and business workflow structure.

### Confirmed signals
- open-source HR/payroll platform
- large functional scope
- Frappe ecosystem

### Strengths
- active ecosystem
- structured business workflows
- potential reuse in HR handoff areas later

### Weaknesses
- not ATS-first
- too broad
- likely still requires large custom build for modern candidate acquisition portal and agency process handling

### Recruit-OS verdict
**Secondary option only. Useful if we want broader HR stack alignment later.**

---

## 13) ATS-OpenSource
**Repo:** <https://github.com/AbrahamCB/ats-opensource>

### What it is
A starter/open project for applicant tracking with common ATS features listed.

### Confirmed signals
- roles/auth
- job postings
- candidate application tracking
- resume parsing planned
- interview scheduling planned
- analytics/reporting planned
- React/Node/Mongo direction

### Strengths
- useful as a learning/reference scaffold
- simple enough to inspect quickly

### Weaknesses
- reads more like a starter project / educational base than a mature production ATS
- roadmap-heavy
- weak evidence of enterprise readiness

### Recruit-OS verdict
**Not a serious primary foundation.**
Good for ideas, not for adoption.

---

## 14) AdaptNXT Recruitment OS
**Site:** <https://adaptnxt.com/solutions/ai-ats-system>

### What it is
A public page describing an open-source AI-driven ATS / Recruitment OS concept.

### Confirmed signals
- Google Drive sync
- AI shortlisting
- round-wise assignments
- collaborative feedback
- custom job pipeline
- open-source positioning on marketing page

### Weaknesses
- in this research pass, I did **not** confirm a reusable public OSS repo
- marketing copy is not the same thing as adoptable open-source software

### Recruit-OS verdict
**Not countable as a serious adoption candidate unless we find the actual codebase.**
Included here as a note, not as a recommendation.

---

## Comparison table

| Option | ATS-first? | Modern stack? | Career portal / job board | Custom workflow depth | Production maturity | Recruit-OS fit |
|---|---|---:|---:|---:|---:|---|
| Reqcore | Yes | High | Yes | Medium | Medium | **High** |
| OpenCATS | Yes | Low | Medium | Medium | Medium | Medium |
| Vidur | Yes-ish | High | Yes | Medium/High | Low | **High for study** |
| SpotAxis | Yes | Low | Yes | Medium | Low | Low/Medium |
| OpenTalent | Yes | Low/Medium | Unclear/Partial | Medium | Low/Medium | Medium |
| EazyRecruit | Yes | Medium | Yes | Medium/High | Medium | Medium/High |
| Plutomi | Applicant/workflow-first | High | Partial/Configurable | High | Medium | Medium |
| pyoupyou | Recruiting software | Medium | Unclear | Medium | Medium | Medium |
| ERPNext | No | Medium | Partial via customization | Medium | High | Low/Medium |
| Odoo | No | Medium | Partial via module/customization | Medium | High | Low/Medium |
| OrangeHRM | No | Medium | Low/Partial | Low/Medium | High | Low |
| Frappe HRMS | No | Medium | Low/Partial | Low/Medium | High | Low |
| ATS-OpenSource | Yes-ish | Medium | Partial | Low | Low | Low |

---

## What this means for Recruit-OS

## The honest answer

There are open-source ATS systems out there, but most fall into one of four buckets:

1. **old but real ATS** — OpenCATS
2. **modern but early ATS** — Reqcore, Vidur
3. **recruitment software with useful ideas but weaker product maturity** — OpenTalent, SpotAxis, EazyRecruit, pyoupyou
4. **generic ERP/HR platforms with recruitment modules** — Odoo, ERPNext, OrangeHRM, Frappe HRMS

That means we have options, but no perfect drop-in answer.

---

## Recommended path

## Option A — best practical route
**Use Reqcore + selective borrowing from Vidur/OpenCATS/EazyRecruit as the starting benchmark, not as the unquestioned permanent core.**

Why:
- Reqcore is the strongest modern ATS-native base discovered
- Vidur has strong portal/plugin/extensibility thinking
- OpenCATS shows proven ATS workflow shape
- EazyRecruit shows broader recruiting lifecycle coverage

This gives us:
- a modern ATS codebase to inspect or fork
- a realistic feature benchmark
- a way to avoid reinventing job board + applications + pipeline basics
- flexibility to keep our long-term truth in our own Postgres schema and OpenClaw workflow layer

---

## Option B — conservative route
**Use open-source ATS platforms only as references and build Recruit-OS directly on our own architecture.**

This makes sense if:
- none of the repos are production-grade enough for our standards
- we want full control over data model and transition from Manatal
- we care more about owning the core than saving short-term build time

This is probably the cleaner long-term architecture.
But it costs more implementation effort up front.

---

## Option C — bad route
**Adopt a giant ERP/HR suite like Odoo/ERPNext/OrangeHRM as the main platform.**

I do **not** recommend this right now.

Reason:
we are not trying to become a generic business suite. We are trying to build a recruitment operating system with:
- owned candidate intake
- recruiter workflows
- approvals
- grounded workflow state
- OpenClaw-native specialist agents

ERP gravity will fight that.

---

## My recommendation

If we want the highest signal next step, do this:

1. **Deep-dive Reqcore codebase first**
   - data model
   - job board / apply flow
   - application forms
   - candidate pipeline
   - org model

2. **Deep-dive Vidur second**
   - career site architecture
   - plugin system
   - candidate shortlisting patterns

3. **Deep-dive OpenCATS third**
   - mature ATS entities, statuses, notes, and recruiter workflow expectations

4. **Then decide one of two paths:**
   - fork/adapt Reqcore as accelerator, or
   - build Recruit-OS cleanly using lessons from these systems

My current lean:

**Do not fully bet the company on an existing OSS ATS as-is.**

Instead:
- use **Reqcore as the strongest codebase to inspect/fork selectively**
- use **Vidur/OpenCATS/EazyRecruit as comparative references**
- keep **Recruit-OS architecture owned**, with our own DB and OpenClaw-native orchestration

That gives us the speed benefit of open source without inheriting someone else’s product constraints as our destiny.

---

## Suggested next research pass

If we continue from here, the next valuable step is not more shallow list-building.

It is this:

### Phase 2 research
For the top 3–4 candidates, extract:
- exact entity model
- application pipeline model
- custom form/question support
- file/document model
- API quality
- self-host/deployment complexity
- multi-tenant support
- recruiter UI quality
- candidate portal quality
- how hard it would be to sync with Manatal during transition
- how much code is reusable vs throwaway

---

## Final recommendation in one line

**Yes, reuse open-source ATS work — but treat it as an accelerator and reference library, not as unquestioned core truth. Reqcore is the strongest modern candidate; OpenCATS is the strongest legacy ATS reference; Vidur is the most interesting portal/plugin-era contender.**
