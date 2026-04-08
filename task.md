# Recruit-OS Task List

This file is the practical execution list for turning the current planning repo into a buildable Recruit-OS.

---

## Phase 0 — Repo and architecture alignment
- [x] Review existing planning docs
- [x] Define OpenClaw-native architecture direction in `plan.md`
- [x] Research open-source ATS options in `open-source-ats.md`
- [ ] Align `BRD.md`, `task.md`, `CLAUDE.md` with the new architecture
- [ ] Create `/docs` structure for deeper technical design docs
- [ ] Initialize git repo for the project
- [ ] Define ADR process for future architecture decisions

---

## Phase 1 — Truth model and system foundation

### 1.1 Data model
- [ ] Define canonical Postgres schema for:
  - users
  - teams
  - clients
  - client_contacts
  - vacancies
  - candidates
  - applications
  - interviews
  - approvals
  - activities
  - documents
  - evidence_items
  - workflow_runs
  - workflow_events
  - integration_accounts
- [ ] Define candidate deduplication rules
- [ ] Define source-system mapping fields for Manatal transition
- [ ] Define application-vs-candidate rules explicitly
- [ ] Define audit/event model

### 1.2 Workflow foundation
- [ ] Define vacancy workflow states
- [ ] Define application workflow states
- [ ] Define approval object and lifecycle
- [ ] Define task envelope / handoff contract
- [ ] Define retry, escalation, and timeout rules
- [ ] Define evidence-reference format for AI outputs

### 1.3 Security and governance
- [ ] Define RBAC model
- [ ] Define reviewer roles for approvals
- [ ] Define sensitive-action policy list
- [ ] Define audit logging standards
- [ ] Define document/data retention assumptions

---

## Phase 2 — Candidate portal ownership

### 2.1 Portal scope
- [ ] Define owned portal information architecture
- [ ] Define jobs list page requirements
- [ ] Define job detail page requirements
- [ ] Define application form/question model
- [ ] Define CV/document upload flow
- [ ] Define consent/privacy capture requirements
- [ ] Define candidate account/profile requirements
- [ ] Define my-applications flow
- [ ] Define open application/speculative application flow

### 2.2 Portal build decisions
- [ ] Decide whether to fork/reuse parts of Reqcore, Vidur, or build clean
- [ ] Document OSS reuse decision and rationale
- [ ] Define portal/backend boundary
- [ ] Define public API requirements for jobs and applications
- [ ] Define file storage model for portal uploads

### 2.3 Transition behavior
- [ ] Decide whether phase-1 portal dual-writes to Manatal or syncs asynchronously
- [ ] Define reconciliation rules for portal-created records
- [ ] Define failure handling when portal write succeeds but Manatal sync fails

---

## Phase 3 — Manatal transition architecture

### 3.1 Responsibility boundaries
- [ ] Define what Manatal remains responsible for in transition phase 1
- [ ] Define what Recruit-OS becomes responsible for first
- [ ] Define source-of-truth boundary by entity and phase
- [ ] Define sync ownership and conflict rules

### 3.2 Integration work
- [ ] Document Manatal integration assumptions
- [ ] Define record mapping model
- [ ] Define sync event log model
- [ ] Define retry/error queue behavior
- [ ] Define backfill/import strategy for historical data
- [ ] Define cutover criteria for promoting owned DB to primary truth

---

## Phase 4 — OpenClaw-native worker architecture

### 4.1 V1 workers
- [ ] Specify Vacancy Intake Extractor input/output schema
- [ ] Specify JD Generator input/output schema
- [ ] Specify Candidate Matcher input/output schema
- [ ] Specify Submission Pack Generator input/output schema

### 4.2 Worker guardrails
- [ ] Define worker permissions boundary
- [ ] Define no-direct-state-mutation rule in implementation terms
- [ ] Define confidence and missing-fields contract
- [ ] Define evidence citation contract
- [ ] Define approval-blocked action behavior

### 4.3 Orchestration
- [ ] Define workflow engine choice: Inngest vs Temporal
- [ ] Define how OpenClaw triggers or participates in workflow tasks
- [ ] Define how human approvals feed back into workflow progression
- [ ] Define failure, retry, and escalation behavior for worker tasks

---

## Phase 5 — Internal recruiter/admin application

### 5.1 Core UI
- [ ] Define recruiter dashboard
- [ ] Define admin dashboard
- [ ] Define approvals queue
- [ ] Define vacancy detail page
- [ ] Define candidate detail page
- [ ] Define application pipeline view
- [ ] Define activity timeline UI
- [ ] Define evidence inspection UI

### 5.2 Reporting
- [ ] Define basic KPI dashboard
- [ ] Define funnel conversion dashboard
- [ ] Define source quality dashboard
- [ ] Define recruiter activity dashboard
- [ ] Define bottleneck/stalled-item alerts

---

## Phase 6 — OSS ATS reuse decision

### 6.1 Top candidates to inspect deeply
- [ ] Reqcore
- [ ] Vidur
- [ ] OpenCATS
- [ ] EazyRecruit

### 6.2 Deep-dive checklist for each
- [ ] entity model
- [ ] workflow/pipeline model
- [ ] portal/job board quality
- [ ] application form support
- [ ] document/file handling
- [ ] API quality
- [ ] deployment complexity
- [ ] modernization risk
- [ ] reusability vs throwaway ratio

### 6.3 Decision output
- [ ] Produce decision memo: build clean vs fork Reqcore vs hybrid
- [ ] Record decision in repo docs / ADR

---

## Phase 7 — Monorepo / implementation scaffold
- [ ] Create target repo structure:
  - `apps/web`
  - `apps/worker`
  - `packages/db`
  - `packages/types`
  - `packages/workflow`
  - `packages/ai`
  - `packages/integrations`
  - `packages/ui`
  - `packages/config`
  - `docs/architecture`
  - `docs/adrs`
- [ ] Choose package manager / monorepo tool
- [ ] Scaffold TypeScript project setup
- [ ] Scaffold DB package and schema package
- [ ] Scaffold workflow package
- [ ] Scaffold integrations package

---

## Immediate next actions
- [ ] Update the remaining docs so the repo tells one coherent story
- [ ] Create `docs/portal-architecture.md`
- [ ] Create `docs/manatal-transition.md`
- [ ] Create `docs/agent-map.md`
- [ ] Create `docs/data-model.md`
- [ ] Start the OSS ATS deep-dive on Reqcore, Vidur, OpenCATS
