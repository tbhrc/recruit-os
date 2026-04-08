# Business Requirements Document
# Recruit-OS / Recruitment Agency Operating System
# Version 2.0
# Prepared for Talent Bridge Dubai

---

## 1. Purpose

This document defines the business requirements for **Recruit-OS**: an **OpenClaw-native recruitment operating system** for Talent Bridge Dubai.

This is **not** a generic ATS replacement document.
It is the requirements layer for building a controlled, agentic recruitment system with:
- owned workflow state
- owned database
- owned candidate portal
- staged migration away from Manatal
- specialist AI workers and OpenClaw orchestration
- human approvals on sensitive actions

The goal is to stop thinking in terms of “chatbot helpers” and define a real operating system for agency recruitment.

---

## 2. Executive Summary

Talent Bridge currently operates with **Manatal as the live operational source of truth**.
That is the current reality and must be respected during transition.

But the long-term target is different:
- candidates should apply through **Talent Bridge’s own portal**
- candidate/application data should land in **Talent Bridge’s own backend and database**
- workflows should be governed by **Recruit-OS**, not by ATS UI limitations
- OpenClaw should orchestrate specialist workers against grounded records, not chat memory

So the system must support **two states of truth across time**:

### Current-state truth
- Manatal is the operating system of record for live recruitment operations today.

### Target-state truth
- Recruit-OS, backed by owned Postgres and owned workflow state, becomes the primary operational system.
- Manatal becomes a migration dependency, transitional adapter, or secondary sink until fully retired or reduced.

This means the business requirement is **not** “replace Manatal immediately.”
It is:

**build an owned recruitment operating system that can coexist with Manatal first, then gradually take over the front door, data model, workflow control, and system truth.**

---

## 3. Business Objectives

## 3.1 Strategic objectives
- own the candidate intake layer
- own the candidate and application database
- reduce dependency on third-party ATS platforms
- create a system that can scale with Talent Bridge workflows, not vendor assumptions
- turn recruitment operations into a durable internal capability

## 3.2 Delivery objectives
- convert messy vacancy input into structured, usable records
- speed up JD generation and posting readiness
- improve candidate screening consistency
- improve shortlist quality
- reduce recruiter busywork and duplicated admin
- support recruiter-driven execution with AI assistance, not uncontrolled automation

## 3.3 Operational objectives
- keep workflow state in structured records
- ensure every action is auditable
- prevent contradictory actions across recruiters/workers
- enforce approval gates for sensitive actions
- allow staged migration from Manatal without operational chaos

## 3.4 Intelligence objectives
- measure funnel conversion by vacancy, recruiter, and source
- identify bottlenecks and delays
- measure source quality and submission quality
- create reusable operational insight across commercial and delivery functions

---

## 4. Product Positioning

Recruit-OS is not just:
- an ATS
- a CRM
- a job board
- an AI wrapper over prompts

It is a **workflow-controlled recruitment operating system** with four clear layers:

1. **Portal layer**
   - public jobs
   - job details
   - apply flow
   - candidate profile/account
   - consent/privacy handling

2. **Operational application layer**
   - recruiters
   - admins
   - approvals
   - pipelines
   - records
   - reporting

3. **Workflow and control layer**
   - state progression
   - retries
   - timers
   - escalations
   - approvals
   - policy checks

4. **AI worker layer**
   - bounded outputs only
   - extraction
   - drafting
   - scoring
   - summarization
   - no free-form control of system state

---

## 5. Scope

## 5.1 In scope for Recruit-OS foundation
- client records
- client contacts
- vacancy intake and structured vacancy records
- candidate profiles
- application records
- candidate documents
- workflow states
- approval system
- activity timeline
- evidence capture
- owned jobs portal
- owned application forms
- recruiter/admin dashboard
- Manatal integration and sync during transition
- AI-assisted extraction, drafting, scoring, and pack generation

## 5.2 In scope for phase 1
- owned jobs list and job detail pages
- owned application intake
- Postgres-backed candidate/application data model
- workflow engine
- approval gates
- Manatal sync adapter
- vacancy intake extractor
- JD generator
- candidate matcher/scoring
- submission pack generator
- basic dashboards

## 5.3 Out of scope for phase 1
- fully autonomous outreach sending
- fully autonomous interview scheduling
- autonomous salary negotiations
- autonomous rejection actions
- uncontrolled browser-driven record mutation
- “agent decides everything” systems

---

## 6. Core Principles

## 6.1 Database is truth
Workflow state must live in structured records, not prompts, chats, or agent memory.

## 6.2 Workflow controls state
Only the workflow/control layer may move records through stages.
AI workers may recommend, draft, extract, or score.
They do not freely mutate operational truth.

## 6.3 Human approvals remain mandatory
Sensitive actions must remain blocked until explicitly approved.

## 6.4 Evidence over vibe
Scoring, ranking, and recommendations must point to evidence.

## 6.5 Own the front door first
The first major ownership move is the candidate-facing portal, forms, and intake path.

## 6.6 Transitional realism
Manatal is current truth today.
The system must coexist with that fact before replacing it.

---

## 7. Current-State and Target-State Model

## 7.1 Current state
- careers.talentbridgedubai.com is currently candidate-facing through Manatal
- candidate data and live recruiting operations currently sit in Manatal
- existing operational data volume is significant
- migration must not break current delivery execution

## 7.2 Target state
- Talent Bridge owns the public jobs and application portal
- applications first land in Talent Bridge-owned backend/database
- Recruit-OS owns workflow state and approvals
- Manatal is eventually reduced to:
  - sync target,
  - historical dependency,
  - or retired system

## 7.3 Transitional state
During migration, the system must support:
- dual-write or controlled sync patterns
- reconciliation checks
- source-of-truth boundaries by phase
- clear auditability of what system produced or changed what record

---

## 8. Core Business Objects

## 8.1 Client
Minimum fields:
- client_id
- company_name
- industry
- status
- service_lines
- notes
- communication_preferences
- historical_feedback

## 8.2 ClientContact
Minimum fields:
- contact_id
- client_id
- full_name
- title
- email
- phone
- relationship_status
- notes

## 8.3 Vacancy
Minimum fields:
- vacancy_id
- client_id
- role_title
- department
- location
- salary_min
- salary_max
- currency
- employment_type
- must_haves
- nice_to_haves
- screening_questions
- source_system
- source_record_id
- approval_status
- vacancy_status
- jd_version

## 8.4 Candidate
Minimum fields:
- candidate_id
- full_name
- email
- phone
- current_location
- visa_status
- notice_period
- current_salary
- expected_salary
- source
- source_url
- primary_resume_document_id
- duplicate_group_key

## 8.5 Application
Important rule:
A candidate is **not** permanently tied to one vacancy.

Use:
- `Candidate` = reusable person record
- `Application` = candidate’s relationship to a specific vacancy

Minimum fields:
- application_id
- candidate_id
- vacancy_id
- source_channel
- applied_at
- current_stage
- screening_status
- assessment_status
- interview_status
- final_recommendation
- source_system
- source_record_id

## 8.6 Interview
Minimum fields:
- interview_id
- application_id
- interview_type
- scheduled_at
- transcript_document_id
- structured_scores
- contradictions
- evidence_points
- recommendation

## 8.7 Approval
Minimum fields:
- approval_id
- target_entity_type
- target_entity_id
- requested_action
- requested_by
- reviewer
- status
- rationale
- evidence_snapshot
- created_at
- decided_at

## 8.8 Activity / Audit Log
Minimum fields:
- activity_id
- entity_type
- entity_id
- actor_type
- actor_name
- action_type
- status
- timestamp
- notes
- correlation_id

---

## 9. Workflow States

## 9.1 Vacancy workflow
Draft → Intake Review → Approved → JD Ready → Posted → Sourcing → Screening → Shortlist → Submitted → Closed

## 9.2 Application workflow
New → Contacted → Responded → Screened → Assessed → Interviewed → Shortlisted → Submitted → Offer → Placed / Rejected / Dropped

## 9.3 Core rule
No AI worker moves records freely through the system.
Only the workflow layer can do that after validating rules, approvals, and required inputs.

---

## 10. Approval Gates

Approval is required for:
- first client outreach
- JD publication
- candidate submission to client
- salary discussion actions
- sensitive rejection actions
- scoring/rule changes
- any workflow override performed outside normal policy

The system must block execution until an authorized human approves.

---

## 11. OpenClaw-Native Agent Model

Recruit-OS should be designed for **OpenClaw orchestration with bounded specialist workers**, not free-form autonomous chaos.

## 11.1 Core workers for v1
- Vacancy Intake Extractor
- JD Generator
- Candidate Matcher
- Submission Pack Generator

## 11.2 Later workers
- Interview Summarizer
- Follow-up Draft Generator
- Analytics Narrator
- Commercial lead qualification/support workers

## 11.3 Guardrails for all workers
- strict input schema
- strict output schema
- confidence score
- evidence references
- missing-fields list
- no silent assumption-making
- no unauthorized direct state mutation

---

## 12. Portal Requirements

The owned candidate portal must eventually cover:
- jobs list
- job detail pages
- apply flow
- CV upload
- custom application questions
- candidate account/profile
- my applications
- open application / speculative application
- consent/privacy records
- referral-capable flows later if needed

The portal must be brand-controlled and not dependent on Manatal as the permanent front door.

---

## 13. Integration Requirements

## 13.1 Manatal integration
During transition, the system must support Manatal as current operational truth.
Required capabilities:
- import/sync vacancies
- import/sync candidates/applications where needed
- map source IDs
- log sync events
- handle retries/failures
- preserve auditability

## 13.2 Microsoft 365 integration
Required for:
- email support
- calendar/interview coordination later

## 13.3 Future integrations
May include:
- job boards
- WhatsApp/Telegram-supported recruiter workflows
- assessment tools
- document signing

---

## 14. Non-Functional Requirements

- auditability
- traceability
- security and access control
- modularity
- replaceable workers/services
- durable workflow execution
- low operational ambiguity
- reviewable evidence-backed decisions
- reliable sync and retry handling

---

## 15. OSS ATS Reuse Requirement

Recruit-OS must not assume all ATS features need to be invented from zero.

The product strategy should evaluate open-source ATS platforms as:
- code reuse opportunities
- workflow references
- portal references
- temporary accelerators

Current strongest candidates identified in repo research:
- **Reqcore** — strongest modern ATS candidate
- **Vidur** — strong portal/plugin-era contender
- **OpenCATS** — strongest legacy ATS reference
- **EazyRecruit** — broad recruiting workflow reference

Business requirement:
**reuse existing OSS where it genuinely saves time, but keep Recruit-OS architecture, data truth, and orchestration owned.**

---

## 16. Implementation Sequence Requirements

## Phase 1
- owned Postgres schema
- workflow engine
- approval system
- audit log
- vacancy intake extractor
- JD generator
- candidate/application core records
- owned jobs portal + application intake
- Manatal sync adapter

## Phase 2
- candidate matcher/scoring
- recruiter dashboard
- submission pack generator
- reporting dashboards
- duplicate detection
- evidence store improvements

## Phase 3
- deeper portal/account flows
- interview coordination support
- M365 integration expansion
- controlled follow-up workflows

## Phase 4
- analytics feedback loops
- optimization layer
- broader sourcing/commercial workers
- staged reduction of Manatal dependency

---

## 17. Final Requirement in Plain English

Talent Bridge needs to stop depending on a third-party ATS as the forever operating core.

But it also should not rip out Manatal blindly or build fantasy autonomous agents.

The required system is:
- owned
- workflow-controlled
- database-grounded
- OpenClaw-native
- approval-gated
- capable of starting beside Manatal
- capable of eventually replacing Manatal as the real operating system
