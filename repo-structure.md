# Recruit-OS Repository Structure

## Purpose

This file defines the **target monorepo structure** for Recruit-OS.

It exists to stop the repo turning into random files and half-decided folders.
The structure below is designed to match the actual Recruit-OS architecture already defined elsewhere in this repo:
- owned candidate portal
- owned Postgres-backed truth
- workflow-controlled state progression
- bounded AI workers
- staged Manatal transition
- recruiter/admin internal app

This is the **intended implementation structure**, not just a vague folder sketch.

---

## Design principles for repo layout

1. **App code and shared domain logic must be separated**
2. **Workflow logic must not be buried inside random UI code**
3. **Integrations must be isolated behind adapters**
4. **AI worker logic must be bounded and testable**
5. **Database/domain model must be a first-class package**
6. **Docs and ADRs must live in the repo, not only in chat**
7. **The structure should support phased implementation, not just day-one perfection**

---

## Recommended target structure

```txt
recruit-os/
  apps/
    web/
    worker/
    api/
  packages/
    db/
    domain/
    workflow/
    ai/
    integrations/
    auth/
    ui/
    config/
    observability/
    utils/
  docs/
    architecture/
    adrs/
    integrations/
    operations/
    product/
  infra/
    docker/
    scripts/
    hosting/
  tests/
    e2e/
    integration/
    fixtures/
  scripts/
  .github/
  AGENTS.md
  CHANGELOG.md
  CLAUDE.md
  GEMINI.md
  BRD.md
  plan.md
  task.md
  open-source-ats.md
  openclaw-mini-alt.md
  repo-structure.md
```

---

## Top-level folder responsibilities

## `apps/`
This holds runnable applications.

### `apps/web/`
Primary product application.

This should eventually contain:
- recruiter dashboard
- admin dashboard
- approvals UI
- pipeline views
- entity detail pages
- reporting views
- candidate portal
- jobs list
- job detail pages
- apply flow
- candidate account/profile
- my applications

Bluntly:
if possible, keep the internal app and candidate portal in one coherent app unless there is a strong reason to split them.

### `apps/worker/`
Background execution layer.

This should contain:
- workflow-triggered background jobs
- AI task runners
- sync jobs
- reconciliation jobs
- scheduled maintenance tasks
- notification preparation logic

This is where async execution belongs.
Not in random controller files.

### `apps/api/`
Optional separate API app.

Only create this if needed.
If Next.js full-stack is enough for v1, do **not** split the API just to look “enterprise.”

Use this only if:
- the web app should stay thin
- multiple clients will consume the API
- workflow/worker/web concerns need hard runtime separation

Default advice:
**start without this unless it becomes clearly necessary.**

---

## `packages/`
This holds shared logic that should not be tightly coupled to one app.

## `packages/db/`
Database package.

Should contain:
- schema definitions
- migrations
- seeds
- DB client setup
- persistence helpers
- query helpers

This is one of the most important packages in the repo because Postgres is the truth layer.

## `packages/domain/`
Core business/domain model package.

Should contain:
- domain entities
- business invariants
- stage enums
- value objects
- shared domain services
- validation that is business-rule specific, not just UI form validation

This package prevents the app from becoming “whatever the DB currently looks like.”

## `packages/workflow/`
Workflow and orchestration logic.

Should contain:
- workflow definitions
- stage transition rules
- approval blockers
- retry/escalation logic
- task envelopes
- event handlers
- workflow state helpers

Critical rule:
this package controls operational progression.
AI packages do not own stage movement.

## `packages/ai/`
Bounded AI worker logic.

Should contain:
- vacancy intake extractor logic
- JD generation logic
- candidate scoring/matching logic
- submission pack generation logic
- schemas for AI inputs/outputs
- evidence extraction helpers
- provider abstraction wrappers if needed

Do **not** let this package become an uncontrolled prompt junk drawer.

## `packages/integrations/`
External system adapters.

Should contain:
- Manatal adapter
- Microsoft 365 adapter
- job board adapters later
- email/calendar connectors later
- sync mappers
- reconciliation helpers

This package should isolate vendor-specific mess from the rest of the system.

## `packages/auth/`
Authentication and authorization helpers.

Should contain:
- auth configuration
- session helpers
- RBAC rules
- permission checks
- approval reviewer access rules

## `packages/ui/`
Shared UI primitives and design system components.

Should contain:
- reusable components
- shared layouts
- table/list/detail patterns
- approval badges/status chips
- common recruiter UI patterns

## `packages/config/`
Shared configuration.

Should contain:
- tsconfig base
- eslint config
- prettier config if used
- env schema definitions
- common build/runtime config

## `packages/observability/`
Monitoring/tracing/logging helpers.

Should contain:
- structured logging helpers
- error reporting setup
- tracing helpers
- correlation ID utilities
- audit/logging helpers where appropriate

This matters because Recruit-OS must be auditable and reviewable.

## `packages/utils/`
Small generic utilities.

Use with restraint.
Do not dump business logic here just because you are lazy.

---

## `docs/`
This should become the durable deep-design area.

## `docs/architecture/`
For technical architecture docs such as:
- system context
- module boundaries
- workflow engine design
- portal architecture
- sync architecture
- security model

## `docs/adrs/`
Architecture Decision Records.

Use this for decisions like:
- Inngest vs Temporal
- Next.js full-stack vs split API
- Reqcore fork vs clean build
- Manatal sync strategy

## `docs/integrations/`
For integration-specific docs:
- Manatal mapping
- M365 integration design
- job board integration notes

## `docs/operations/`
For operational runbooks:
- deployment runbooks
- sync failure handling
- data reconciliation procedures
- approval override handling

## `docs/product/`
For product-level design docs:
- candidate portal flows
- recruiter workflow UX
- approvals UX
- dashboard definitions

---

## `infra/`
Infrastructure-related material.

## `infra/docker/`
Container and local dev setup.

## `infra/scripts/`
Infra/bootstrap/deploy helper scripts if they are infrastructure-specific.

## `infra/hosting/`
Hosting/deployment definitions and environment notes.
Could later include Terraform or platform config if actually needed.

Do not create Terraform just because it looks serious.
Only add infra complexity when deployment reality demands it.

---

## `tests/`
Testing should be separated by concern.

## `tests/e2e/`
End-to-end flows such as:
- create vacancy
- approve JD
- apply to job
- move candidate through pipeline
- sync candidate to Manatal

## `tests/integration/`
Integration and package-level tests such as:
- workflow transition rules
- sync mapping
- approval logic
- AI output schema validation

## `tests/fixtures/`
Sample data for:
- vacancy payloads
- candidate records
- resumes
- application forms
- sync event samples

---

## `scripts/`
General repo scripts.

Examples:
- `sync-agent-mirrors.py`
- bootstrap scripts
- dev scripts
- code generation helpers
- repo maintenance scripts

Rule:
repo scripts go here.
Infra-only scripts go under `infra/`.

---

## `.github/`
Repository automation and standards.

Should eventually contain:
- GitHub Actions
- issue templates
- pull request templates
- CODEOWNERS if needed

This is worth doing once implementation starts seriously.

---

## Suggested implementation sequence by structure

## Phase 1 — minimum buildable skeleton
Start with:
- `apps/web`
- `apps/worker`
- `packages/db`
- `packages/domain`
- `packages/workflow`
- `packages/ai`
- `packages/integrations`
- `packages/config`
- `scripts/`
- `docs/architecture`
- `docs/adrs`

That is enough to build a serious v1 foundation.

## Phase 2 — expand product depth
Add or deepen:
- `packages/ui`
- `packages/auth`
- `packages/observability`
- `docs/product`
- `docs/integrations`
- `tests/integration`
- `tests/e2e`

## Phase 3 — only if needed
Add:
- `apps/api`
- `infra/hosting` complexity
- broader automation under `.github/`

---

## Opinionated defaults

If we start implementation now, my opinionated defaults are:

### Use
- `apps/web` as the main product shell
- `apps/worker` for background jobs and AI tasks
- `packages/db` for schema/truth
- `packages/domain` for core business logic
- `packages/workflow` for stage control
- `packages/integrations` for Manatal/M365 adapters
- `packages/ai` for bounded AI tasks only

### Avoid early
- premature `apps/api`
- over-splitting into 20 tiny packages
- fake microservices
- infra bloat
- random scripts scattered at root

---

## Final recommendation

The original repo-structure note was too small and too generic.

The better structure for Recruit-OS is:
- **one monorepo**
- **one main product app**
- **one worker app**
- **shared packages around DB/domain/workflow/integrations/AI**
- **docs and ADRs kept in-repo**
- **no fake complexity until needed**

If implementation starts next, this file should be treated as the repo scaffold target.
