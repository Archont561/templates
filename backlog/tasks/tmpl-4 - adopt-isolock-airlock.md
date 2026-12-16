---
id: TMPL-4
title: Adopt the Isolock airlock for CI dependency restores
status: To Do
assignee: []
created_date: '2026-12-07'
labels: [catalog, ci]
dependencies: [TMPL-3]
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Replace the `pixi-sandbox` bundle with an Isolock profile so CI restores the locked environment from a reviewed Git storage ref. Follows TMPL-3, which moved task running to Crossgrain.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 `isolock.toml` declares the locked Pixi profile and passes `isolock config check`.
- [ ] #2 A publish workflow pushes reviewed artifacts to the Isolock storage ref and the `pixi-sandbox` publisher is retired.
- [ ] #3 CI restores the environment offline through the generated bootstrap script instead of downloading packages from their registries.
<!-- AC:END -->
