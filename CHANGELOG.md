# CHANGELOG.md

This project uses a simple strict patch-versioning rule for documentation and planning changes.

## Versioning rule
- Start from `0.0.1`
- Bump by **`0.0.1` on every committed change**
- No silent edits
- Every meaningful repo change must be recorded here
- If multiple files are changed in one coherent change set, they can share one version entry

## Changelog standard
This changelog follows a simplified **Keep a Changelog** style:
- `Added`
- `Changed`
- `Fixed`
- `Removed`

## Current version
**0.0.4**

---

## [0.0.4] - 2026-04-08

### Changed
- Rewrote `repo-structure.md` from a minimal folder sketch into a real target monorepo structure for Recruit-OS
- Added package responsibilities, app boundaries, docs/infra/test guidance, and phased implementation structure rules

### Fixed
- Removed overly generic repo-structure guidance that was too shallow to drive actual implementation

---

## [0.0.3] - 2026-04-08

### Added
- Added `scripts/sync-agent-mirrors.py` to auto-generate `CLAUDE.md` and `GEMINI.md` from `AGENTS.md`
- Added generated `GEMINI.md` mirror file

### Changed
- Converted `CLAUDE.md` into a generated mirror of `AGENTS.md`
- Updated `AGENTS.md` to declare mirror-file rules and require sync before commit when agent rules change

---

## [0.0.2] - 2026-04-08

### Added
- Added `CHANGELOG.md` to enforce permanent repo-level change tracking
- Added repo-level `AGENTS.md` with standards for versioning, changelog discipline, documentation updates, and architecture guardrails

### Changed
- Updated `CLAUDE.md` to reflect that the repo is now a real git repository
- Standardized future-agent instructions so repo changes must be recorded in the changelog and version bumped by `0.0.1` each time

### Fixed
- Corrected outdated repo-status guidance that said the folder might not be a git repo

---

## [0.0.1] - 2026-04-08

### Added
- Initial Recruit-OS planning repository committed to git
- Added business requirements, architecture scaffold, task sequencing, ATS research, and OpenClaw alternative research
- Added supporting planning docs including candidate flow, client flow, recruitment process, and repo structure notes

### Changed
- Rewrote core planning docs to align around OpenClaw-native orchestration, owned Postgres truth, owned candidate portal, and staged Manatal transition

---

## Rules for future updates
1. Before committing, determine the next patch version (`+0.0.1`)
2. Add a new top entry above the latest version
3. Summarize all meaningful changes under `Added`, `Changed`, `Fixed`, or `Removed`
4. Keep wording blunt and factual
5. Do not leave major repo changes undocumented
