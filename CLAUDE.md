# CLAUDE.md

> AUTO-GENERATED FILE. DO NOT EDIT DIRECTLY.
> Source of truth: `AGENTS.md`
> To refresh this file, run: `python scripts/sync-agent-mirrors.py`

This file mirrors `AGENTS.md` for Claude Code.

---

# AGENTS.md

This file defines how coding agents and documentation agents must work inside this repository.

If you touch this repo, follow this file.

---

## 1. What this repo is

This repo is for **Recruit-OS**:
- an OpenClaw-native recruitment operating system
- with owned workflow state
- owned Postgres-backed truth
- an owned candidate portal
- bounded specialist AI workers
- approval-gated sensitive actions
- staged transition away from Manatal

This is **not**:
- a generic chatbot project
- a prompt-only multi-agent playground
- an ERP customization repo
- a place where chat context becomes system state

---

## 2. Core architecture rules

### 2.1 Database is truth
All operational truth must live in structured records.
Do not use prompts, chats, or agent memory as the system of record.

### 2.2 Workflow controls state
Agents may:
- extract
- draft
- score
- summarize

Agents may **not**:
- freely move records through workflow stages
- bypass approvals
- invent missing facts
- write uncontrolled state directly into core records

### 2.3 Candidate and application are separate
Never collapse these into one record.
- `Candidate` = person record
- `Application` = candidate-to-vacancy relationship

### 2.4 Human approvals stay mandatory
Approval gates remain required for:
- JD publication
- candidate submission
- salary discussion actions
- sensitive rejection
- scoring/rule changes
- equivalent high-risk actions

### 2.5 Transitional realism is mandatory
Manatal is current operational truth during transition.
Do not design fake instant-cutover architecture.
Design for coexistence, sync, reconciliation, and phased migration.

---

## 3. File reading order for agents

Before making major repo changes, read in this order:
1. `AGENTS.md`
2. `plan.md`
3. `BRD.md`
4. `task.md`
5. `CLAUDE.md`
6. `GEMINI.md`
7. `CHANGELOG.md`
8. any task-specific file being edited

### 3.1 Mirror-file rule
`AGENTS.md` is the source of truth for agent working rules.
`CLAUDE.md` and `GEMINI.md` must mirror it automatically via:
- `python scripts/sync-agent-mirrors.py`

Do not manually maintain conflicting guidance across these files.
If `AGENTS.md` changes, re-run the sync script before commit.

If the task is about ATS reuse, also read:
- `open-source-ats.md`

If the task is about OpenClaw/platform alternatives, also read:
- `openclaw-mini-alt.md`

---

## 4. Changelog and versioning rules

### 4.1 Mandatory changelog discipline
Every meaningful repo change must be recorded in `CHANGELOG.md`.
No silent doc rewrites.
No stealth architecture changes.

### 4.2 Versioning rule
This repo uses a strict lightweight patch sequence:
- start at `0.0.1`
- bump by **`0.0.1` every committed change set**

Examples:
- `0.0.1` → `0.0.2`
- `0.0.2` → `0.0.3`
- `0.0.3` → `0.0.4`

### 4.3 What counts as a change set
One coherent commit/update may use one version entry, even if several related files changed.
Do not create fake version bumps for trivial noise.
Do not skip version bumps for real changes.

### 4.4 Before every commit
Agents must:
1. determine the next version
2. update `CHANGELOG.md`
3. record the change under `Added`, `Changed`, `Fixed`, or `Removed`
4. commit only after changelog is updated

---

## 5. Documentation discipline

If you change the architecture, update the docs.
Do not leave major decisions trapped in chat or code.

At minimum, update whichever file is affected:
- `plan.md` — architecture and implementation shape
- `BRD.md` — business requirements
- `task.md` — work sequencing and execution list
- `AGENTS.md` — source of truth for agent instructions
- `CLAUDE.md` — generated mirror for Claude-oriented tooling
- `GEMINI.md` — generated mirror for Gemini-oriented tooling
- `CHANGELOG.md` — permanent change record
- `open-source-ats.md` — ATS reuse/fork/buy analysis
- `openclaw-mini-alt.md` — platform alternative analysis

If `AGENTS.md` changes, regenerate `CLAUDE.md` and `GEMINI.md` before commit.

If deeper design work appears, create docs under `docs/` rather than stuffing everything into chat.

---

## 6. Git rules

### 6.1 This repo is a real git repo
Use git properly.
Do not pretend changes are done without committing them.

### 6.2 Commit hygiene
Commits should be:
- scoped
- readable
- tied to a changelog entry
- not giant garbage dumps if avoidable

### 6.3 Preferred commit style
Use blunt commit messages, for example:
- `Add repo governance files and changelog rules`
- `Align BRD and task docs with owned portal architecture`
- `Document OSS ATS evaluation and recommendation`

---

## 7. What agents should optimize for

Optimize for:
- clarity
- durability
- auditability
- grounded system design
- future implementation usefulness

Do **not** optimize for:
- sounding clever
- theatrical multi-agent complexity
- speculative autonomy
- vague architecture language
- hiding uncertainty

---

## 8. What not to do

- Don’t invent missing business decisions
- Don’t treat LLM output as truth
- Don’t remove Manatal from transition docs unless the migration plan actually changed
- Don’t overfit the system to generic ERP/HR tools
- Don’t create uncontrolled agent autonomy
- Don’t make major repo changes without updating the changelog
- Don’t commit without bumping the patch version in `CHANGELOG.md`

---

## 9. Practical default for future agents

If asked to change this repo:
1. read the governing docs first
2. make the smallest coherent set of changes that solves the task
3. update `CHANGELOG.md`
4. if `AGENTS.md` changed, run `python scripts/sync-agent-mirrors.py`
5. bump the patch version by `0.0.1`
6. commit the change
7. push if remote workflow is available and appropriate

That is the default operating standard for this repository.
