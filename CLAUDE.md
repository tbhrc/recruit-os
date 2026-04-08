# CLAUDE.md

This file tells coding agents how to work in this repo.

## Current status
- This repo is still **planning-first**, not implementation-ready yet.
- The main architecture direction lives in:
  - `plan.md`
  - `BRD.md`
  - `task.md`
  - `open-source-ats.md`
- No build/lint/test commands are defined yet because the implementation scaffold does not exist yet.
- The folder is now a **real git repo** and changes should be committed cleanly.
- Repo governance now also depends on:
  - `AGENTS.md`
  - `CHANGELOG.md`

---

## What this repo is actually building

This repo is for **Recruit-OS**:
- an **OpenClaw-native recruitment operating system**
- with **owned workflow state**
- **owned Postgres-backed data truth**
- an **owned candidate portal**
- **specialist bounded AI workers**
- **human approvals for sensitive actions**
- a **staged transition away from Manatal**

This is **not**:
- a prompt-only agent swarm
- a chatbot with ATS features stapled on
- an ERP customization project
- a system where chat context is treated as state

---

## Hard architectural rules

## 1) Database is truth
State must live in structured records.
Do not design around prompt memory, chat continuity, or agent-local memory.

## 2) Workflow engine controls stage movement
AI workers can:
- extract
- draft
- score
- summarize

AI workers cannot:
- freely mutate workflow state
- bypass approvals
- invent missing facts

## 3) Candidates and applications are separate
Do **not** permanently tie a person to one vacancy.

Use:
- `Candidate` = person record
- `Application` = relationship between candidate and vacancy

## 4) Human approvals stay in the loop
The following must remain approval-gated:
- JD publication
- candidate submission
- salary discussion actions
- sensitive rejection
- scoring/rule changes
- any equivalent high-risk action

## 5) Portal ownership matters
The owned jobs/apply portal is a major part of the strategy.
Do not assume Manatal-hosted career pages remain the long-term front door.

## 6) Transitional realism matters
Manatal is the **current** operational truth.
Do not design a fantasy instant cutover.
Design for coexistence, sync, reconciliation, and staged migration.

---

## Current target system shape

## Main layers
1. **Portal layer**
   - jobs list
   - job detail
   - apply flow
   - candidate account/profile
   - my applications

2. **Internal application layer**
   - recruiter dashboard
   - admin dashboard
   - approval queues
   - pipeline views
   - entity detail pages
   - reporting

3. **Workflow/control layer**
   - state transitions
   - retries
   - timers
   - escalations
   - task creation
   - approvals

4. **AI worker layer**
   - vacancy intake extraction
   - JD generation
   - candidate matching/scoring
   - submission pack generation

5. **Data/integration layer**
   - PostgreSQL
   - object storage
   - audit log
   - evidence store
   - Manatal adapter
   - Microsoft 365 adapter later

---

## Suggested implementation direction

Unless repo docs are updated later, the current preferred direction is roughly:
- **frontend:** Next.js
- **backend/services:** TypeScript
- **validation:** Zod
- **database:** PostgreSQL
- **workflow:** Inngest or Temporal
- **storage:** S3-compatible object storage
- **auth:** Auth.js or equivalent

This is a direction, not a locked decision.
If you change a major architecture choice, document why.

---

## OSS ATS reuse guidance

Do not assume we must build every ATS capability from zero.
The repo already contains `open-source-ats.md`, which identifies current strongest candidates:
- **Reqcore** — strongest modern ATS candidate
- **Vidur** — strong portal/plugin-era contender
- **OpenCATS** — strongest legacy ATS reference
- **EazyRecruit** — useful broader recruiting workflow reference

### How to treat existing OSS ATS products
Use them as one of these:
1. **reference architecture**
2. **selective code reuse source**
3. **temporary accelerator / fork candidate**

Do **not** blindly inherit another product’s data model, assumptions, or UX without checking fit against Recruit-OS requirements.

---

## If you are asked to scaffold code

Before creating implementation files, align to these rules:

### Domain model minimum
Expect at least these core entities:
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
- Activity
- EvidenceItem
- WorkflowRun
- WorkflowEvent
- IntegrationAccount

### V1 worker set
- Vacancy Intake Extractor
- JD Generator
- Candidate Matcher
- Submission Pack Generator

### V1 workflows
- Vacancy workflow: Draft → Intake Review → Approved → JD Ready → Posted → Sourcing → Screening → Shortlist → Submitted → Closed
- Application workflow: New → Contacted → Responded → Screened → Assessed → Interviewed → Shortlisted → Submitted → Offer → Placed / Rejected / Dropped

---

## Documentation discipline

If you make major changes, update the relevant docs instead of leaving decisions trapped in code or chat.

At minimum, update whichever of these is affected:
- `plan.md` for architecture
- `BRD.md` for business requirements
- `task.md` for execution sequencing
- `open-source-ats.md` for reuse/buy/fork findings
- `AGENTS.md` for repo working rules
- `CHANGELOG.md` for permanent change tracking and version bumps
- `docs/*` for deeper technical design once created

## Changelog and versioning rule
- Every meaningful repo change must be recorded in `CHANGELOG.md`
- Patch version must bump by `0.0.1` for each committed change set
- Do not commit major repo changes without updating the changelog first

---

## What not to do

- Don’t treat LLM output as authoritative system state.
- Don’t build uncontrolled agent autonomy.
- Don’t collapse candidate and application into one record.
- Don’t make Manatal disappear in docs if transition still depends on it.
- Don’t overfit the system to a generic ERP/HR suite.
- Don’t skip auditability and approvals just to move faster.
- Don’t invent missing business rules and pretend they were decided.

---

## Practical instruction for future coding agents

If asked to build:
1. read `AGENTS.md` first
2. then read `plan.md`
3. then read `BRD.md`
4. then read `task.md`
5. then check `CHANGELOG.md`
6. then check `open-source-ats.md` before reinventing obvious ATS features
7. if making major structural decisions, document them in repo docs and update the changelog before commit
