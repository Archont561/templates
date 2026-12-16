---
id: TMPL-3
title: Adopt Crossgrain as the catalog task runner
status: Done
assignee: []
created_date: '2026-12-07'
labels: [catalog]
dependencies: []
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Replace Tasknest with Crossgrain for catalog task orchestration: workspace manifest, a docs project manifest, standalone tool scripts, and updated CI entry points.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 `crossgrain validate` accepts the workspace and `crossgrain list` shows the catalog and docs tasks.
- [x] #2 CI calls Crossgrain for documents-check, lint, smoke, e2e, and the handbook build chain.
- [x] #3 Tasknest is removed from the Pixi manifest, policy checks, and maintainer docs.
<!-- AC:END -->

## Evidence

<!-- SECTION:EVIDENCE:BEGIN -->
- **AC #1**—`crossgrain validate` prints `Valid: 1 projects, 9 tasks`; `crossgrain plan check` lists documents-check, lint, and smoke ahead of the aggregate `check` task.
- **AC #2**—`ci.yml`, `e2e.yml`, and `pages.yml` invoke `pixi run --locked crossgrain run …`; the docs project owns install, lint, and build with `bun` from the locked environment.
- **AC #3**—`tasknest.toml` is deleted, `pixi.toml` swaps the Tasknest dependency for `crossgrain = "==0.2.0"`; `.alint.yml` watches `crossgrain.toml`, and `tools/` scripts run standalone. The lock file gained the Crossgrain dependency closure as a PyPI-only edit because the authoring sandbox can't reach the Conda channels.
<!-- SECTION:EVIDENCE:END -->
