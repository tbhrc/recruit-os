# Recruitment OS – Architecture Scaffold Plan

## 1) Objective
Define a complete architecture scaffold for Recruit-OS before parallel implementation begins. The goal is to create a buildable structure that multiple OpenClaw workers can follow without producing conflicting or fragmented output.

This system should be built as a **workflow product with AI services**, not as a vague autonomous multi-agent swarm.

---

## 2) Core Principle
**The workflow engine owns operational state. AI workers produce bounded outputs. The database is the source of truth. Humans approve sensitive decisions.**

This is the architectural spine of the system.

---

## 3) Top-Level System Shape

### A. Frontend App
Used by recruiters and admins.

Responsibilities:
- recruiter dashboard
- admin dashboard
- approvals
- pipeline views
- entity detail pages
- reporting views

### B. Core Application Backend
Owns business rules and operational services.

Responsibilities:
- API
- auth
- RBAC
- business rules
- file handling
- integration adapters

### C. Workflow Engine
The real operational controller.

Responsibilities:
- state progression
- retries
- timers
- escalations
- approval blocking
- task creation
- event handling

### D. AI Worker Layer
Bounded AI-capable services that perform specific tasks.

Responsibilities:
- extract structured information
- generate drafts
- score/match candidates
- generate summaries and packs

Non-responsibilities:
- free movement of workflow state
- bypassing approvals
- inventing missing data

### E. Data Layer
The permanent system of record.

Responsibilities:
- PostgreSQL structured data
- object storage for files
- audit log
- evidence store
- workflow events

---

## 4) Recommended V1 Scope
V1 should be a usable internal operating system, not the final grand vision.

### In Scope
- clients
- client contacts
- vacancies
- candidates
- applications
- workflow states
- approval system
- activity timeline
- vacancy intake parsing
- JD generation
- candidate scoring
- shortlist/submission pack generation
- basic reporting dashboard

### Out of Scope
- autonomous outreach sending
- full interview scheduling automation
- advanced analytics intelligence
- autonomous rejection actions
- negotiation automation
- uncontrolled browser-driven operations

---

## 5) Core Domain Model

### Primary Entities
- User
- Team
- Client
- ClientContact
- Vacancy
- Candidate
- Application
- Interview
- Document
- Approval
- Task
- Activity
- EvidenceItem
- WorkflowRun
- WorkflowEvent
- Scorecard
- SubmissionPack
- IntegrationAccount

### Important Modeling Rule
A candidate should **not** be permanently tied to one vacancy.

Use:
- `Candidate` = reusable person record
- `Application` = candidate’s relationship to a specific vacancy

This makes the system much more realistic and extensible.

---

## 6) Module Architecture

### A. Identity and Access Module
Responsibilities:
- users
- teams
- roles
- permissions
- audit visibility

### B. CRM Module
Responsibilities:
- clients
- contacts
- notes
- client history

### C. Vacancy Module
Responsibilities:
- vacancy creation
- intake completeness
- hiring brief
- JD versions
- posting readiness

### D. Candidate Module
Responsibilities:
- candidate profile
- source attribution
- CV/documents
- structured facts
- duplicate detection

### E. Application Pipeline Module
Responsibilities:
- candidate-vacancy relationship
- stage tracking
- recruiter decisions
- shortlisting
- pipeline state

### F. Approval Module
Responsibilities:
- approval requests
- reviewers
- decisions
- rationale logging
- policy gates

### G. Workflow Module
Responsibilities:
- state transitions
- timers
- retries
- task creation
- escalations

### H. AI Services Module
Responsibilities:
- intake extraction
- JD generation
- candidate scoring and matching
- submission/report generation
- interview summarization later

### I. Reporting Module
Responsibilities:
- pipeline stats
- recruiter activity
- source performance
- vacancy conversion

### J. Integration Module
Responsibilities:
- Manatal integration
- Microsoft 365 integration
- future email/calendar/job board integrations

---

## 7) Workflow Model

### Core Rule
**No AI worker moves records freely through the system. Only the workflow module can do that.**

### Vacancy Workflow
- Draft
- Intake Review
- Approved
- JD Ready
- Posted
- Sourcing
- Screening
- Shortlist
- Submitted
- Closed

### Application Workflow
- New
- Contacted
- Responded
- Screened
- Assessed
- Interviewed
- Shortlisted
- Submitted
- Offer
- Placed / Rejected / Dropped

### Workflow Engine Responsibilities
- validate required fields
- check approvals
- create next tasks
- enforce timers
- log state changes
- trigger AI workers
- escalate stalled or blocked items

This workflow layer is the true implementation of the “Ops Controller” concept.

---

## 8) AI Worker Boundaries
Each AI worker must be implemented as a bounded service, not a freeform autonomous actor.

### Every AI Worker Must Have
- strict input schema
- strict output schema
- confidence score
- missing-fields list
- evidence references
- no silent assumptions
- no unauthorized direct database mutation

### V1 AI Workers
1. **Vacancy Intake Extractor**
   - Input: raw brief, notes, transcript, document
   - Output: structured vacancy draft + missing info checklist

2. **JD Generator**
   - Input: approved vacancy draft
   - Output: JD draft, ad copy, screening questions, sourcing keywords

3. **Candidate Matcher**
   - Input: vacancy + candidate/application data
   - Output: hard-match result, weighted score, evidence summary, concerns

4. **Submission Pack Generator**
   - Input: shortlisted applications
   - Output: client-facing summary pack

### Optional Later Workers
- Interview Summarizer
- Follow-up Draft Generator
- Analytics Narrator

---

## 9) Human-in-the-Loop and Approval Design
Sensitive actions must stay human-controlled.

### Approval Gates for V1
- first client outreach
- JD publication
- candidate submission
- salary discussion actions
- sensitive rejection
- scoring/rule changes

### Approval Object Should Include
- target entity
- requested action
- requested by
- reviewer
- status
- rationale
- evidence snapshot
- created_at
- decided_at

### Critical Rule
If approval is required, the action stays blocked until an authorized human approves it.

---

## 10) Data Architecture

### Primary Database
- PostgreSQL

### Why
- relational integrity
- strong constraints
- workflow-friendly
- audit-friendly
- sufficient for early analytics

### File and Evidence Storage
Use object storage for:
- CVs
- briefs
- transcripts
- attachments
- generated packs

### Search Strategy
Start with:
- PostgreSQL search
- optional `pgvector` later

Do **not** start with Elastic unless scale clearly demands it.

---

## 11) Suggested Technical Stack
To keep the system coherent and buildable:

- **Frontend:** Next.js
- **Backend:** TypeScript
- **ORM:** Prisma
- **Validation:** Zod
- **Database:** PostgreSQL
- **Workflow Engine:** Temporal or Inngest
- **Storage:** S3-compatible storage
- **Auth:** Clerk or Auth.js
- **Observability:** Sentry + structured logs

### Current Recommendation
- Use **Inngest** if speed of MVP matters more
- Use **Temporal** if durable long-running workflow orchestration is the top priority from day one

Current recommendation for v1: **Inngest**

---

## 12) Monorepo Scaffold
Suggested repo structure:

```txt
recruit-os/
  apps/
    web/
    worker/
  packages/
    db/
    types/
    workflow/
    ai/
    integrations/
    ui/
    config/
  docs/
    brd/
    architecture/
    adrs/
  infra/
  tests/
```

### Package Responsibilities
- `apps/web` = recruiter/admin UI
- `apps/worker` = async jobs, workflow jobs, AI executions
- `packages/db` = schema, migrations, seed
- `packages/types` = shared types/contracts
- `packages/workflow` = state logic and orchestration
- `packages/ai` = prompts, schemas, AI wrappers
- `packages/integrations` = Manatal, Microsoft 365, future adapters
- `packages/ui` = shared UI components
- `packages/config` = linting, TS config, env schemas

---

## 13) Required Architecture Documents
Before coding in parallel, the repo should contain these docs:

1. `system-overview.md`
   - high-level architecture
   - design principles
   - module map

2. `domain-model.md`
   - entities
   - relationships
   - invariants

3. `workflow-model.md`
   - states
   - triggers
   - approvals
   - retries
   - escalations

4. `ai-worker-contracts.md`
   - worker definitions
   - input/output schemas
   - evidence rules
   - failure behavior

5. `integration-boundaries.md`
   - external systems
   - sync ownership
   - read/write rules
   - conflict handling

6. `repo-structure.md`
   - folder layout
   - package responsibilities

7. `v1-scope.md`
   - what is in
   - what is out
   - acceptance criteria

This is enough documentation to coordinate multiple OpenClaw builders without chaos.

---

## 14) Architecture Decisions to Lock Now
These decisions should be treated as fixed unless there is a very strong reason to revisit them:

- PostgreSQL is the single source of truth
- workflow engine owns operational state
- AI workers are bounded services, not free-roaming agents
- candidate and vacancy are linked via applications
- human approvals block sensitive actions
- monorepo with shared types
- TypeScript-first stack
- v1 is internal ops-first, not public automation-first
- integrations are adapters, not core logic

---

## 15) Remaining Decisions Needed
These are the major choices still requiring explicit confirmation:

1. Workflow engine
   - Temporal
   - Inngest

2. Auth style
   - internal users first
   - multi-tenant from day one

3. Deployment target
   - local/VPS first
   - cloud from day one

4. ATS strategy for v1
   - Recruit-OS as primary workflow system, sync to Manatal
   - Manatal as primary, Recruit-OS as secondary overlay

### Current Recommendation
- **Workflow engine:** Inngest
- **Auth style:** internal users first
- **Deployment target:** local/VPS first
- **ATS strategy:** Recruit-OS as primary workflow truth, Manatal as integration

---

## 16) Build Direction Summary
The system should be built as:
- a recruiter operating platform
- with durable workflows
- backed by structured data
- enhanced by bounded AI workers
- governed by approvals and audit trails

It should **not** be built as a loose autonomous AI swarm.

That architectural discipline is what will make parallel OpenClaw implementation possible.

---

## 17) Tooling Cost and Subscription Utilization Strategy
The goal is to **maximize existing subscriptions first** and only add new paid tools where they are truly necessary.

### A. Existing Assets Already Available
Based on `Hardware, Tools, Subscriptions.xlsx`, the current stack already includes:

#### Hardware
- Main server: Dual Xeon E5-2696 v4, 96 GB RAM, RTX 3070, 1 TB NVMe
- Laptop: Lenovo T495, 32 GB RAM, 256 GB NVMe

#### AI Subscriptions
- ChatGPT Pro — USD 20/month
- Claude Pro — USD 20/month
- Gemini Pro — USD 20/month

#### Business / Productivity
- Microsoft Business Basic — 3 seats at USD 12/month
- Microsoft Business Standard — 1 seat at USD 12/month
- Microsoft Business Basic without Teams — 2 seats at USD 12/month
- Manatal base plan — approx. AED 140/month or about USD 45–50/month total estimate
- Canva Premium — already active
- Hostinger websites plan — already active
- Zoho Invoice — already paid yearly
- Zoho Bookings — already paid yearly

### B. Known Recurring Cost Already Committed
Using only the amounts currently visible in the spreadsheet:

- ChatGPT Pro: USD 20/month
- Claude Pro: USD 20/month
- Gemini Pro: USD 20/month
- Microsoft subscriptions: 6 seats total × USD 12/month = USD 72/month
- Manatal: approx. USD 45–50/month total

### Estimated Known Monthly Spend
- **Approx. USD 177–182/month**, plus:
  - Canva Premium
  - Hostinger
  - domain renewals
  - any yearly Zoho costs already prepaid

This means a meaningful part of the tool budget is already in place.

### C. Cost Strategy for Recruit-OS
The system should be designed to reuse what is already paid for.

#### 1. AI Usage Strategy
Use existing paid AI subscriptions mainly for:
- research
- prompt development
- quality checking
- structured content generation during development

But for the product itself, do **not** architect the system around consumer chat subscriptions.
The application will eventually need API-based AI calls for automation.

**Practical rule:**
- existing subscriptions reduce experimentation cost
- production workflows should use API-backed model access only where required

#### 2. Hosting Strategy
Use the existing hardware first:
- main server can host development, local services, Postgres, object storage, workers, and early staging
- laptop can remain a secondary dev/admin machine

Use Hostinger only where it fits well, such as:
- landing pages
- simple public sites
- lightweight hosting needs

Do **not** force the core Recruit-OS application into weak hosting just because it is prepaid.
The core system needs predictable backend control.

#### 3. Microsoft 365 Strategy
This should be heavily utilized in v1 because you already pay for it.
Use it for:
- recruiter email accounts
- calendar integration
- interview scheduling
- outreach workflows with approval gates
- internal operational communications

This is one of the highest-leverage existing subscriptions.

#### 4. ATS Strategy
Since Manatal already exists, the smart move is:
- keep Recruit-OS as the operational workflow brain
- use Manatal as an integration endpoint where useful
- avoid rebuilding ATS basics unnecessarily in areas Manatal already handles well

But do **not** make Recruit-OS completely dependent on Manatal data ownership if the goal is to create your own operating system.

#### 5. Design and Content Assets
Canva Premium should be reused for:
- employer branding assets
- job ad visuals
- client presentation materials
- shortlist/submission pack polish where needed

#### 6. Finance / Booking Tools
Zoho tools are already paid for, so they should stay in supporting roles where useful.
However, they should remain adjacent business tools, not the architectural center of Recruit-OS.

### D. What New Paid Tools Are Actually Needed?
For v1, the only truly likely new cost categories are:

#### Required / Likely
1. **Database hosting / infrastructure**
   - If self-hosted on the existing server: low additional cash cost
   - If cloud-hosted later: extra monthly cost

2. **Object storage**
   - Can be self-hosted early if desired
   - Cloud object storage cost is usually low at MVP stage

3. **API-based AI usage**
   - this is the main variable future cost
   - cost depends on how much parsing, scoring, summarization, and generation happens inside live workflows

4. **Observability / error monitoring**
   - can start on free tiers
   - paid plan only when volume justifies it

#### Optional / Later
- workflow engine cloud plan, if not self-hosted or self-run
- search infrastructure beyond Postgres
- external email delivery tooling, if Microsoft coverage proves insufficient
- dedicated file parsing/OCR services, if needed at scale

### E. Recommended Cost Posture for V1
The best posture is:
- **reuse current hardware**
- **reuse Microsoft 365**
- **reuse Manatal where valuable**
- **reuse Hostinger for non-core assets**
- **reuse Canva and Zoho as support tools**
- **minimize new SaaS sprawl**
- **only introduce API AI spend where it directly improves operations**

### F. Budget Framing for V1
A realistic framing is:

#### Existing baseline spend
- already roughly **USD 177–182/month known recurring**, plus unspecified active subscriptions and domains

#### Additional likely v1 spend
If built carefully, additional direct monthly spend can stay relatively modest at first, mainly from:
- AI API usage
- optional infra/storage costs
- optional monitoring costs

That means the architecture should be optimized for:
- **high reuse of existing subscriptions**
- **low net new monthly tools**
- **self-host / existing-hardware-first where practical**

### G. Planning Rule
Every new tool added to Recruit-OS should justify itself against this question:

**Can an existing paid tool, server, or subscription already do 80% of this well enough?**

If yes, reuse first.
If no, add the new tool deliberately.
