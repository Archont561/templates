---
id: TMPL-2
title: Pilot a second Copier starter
status: Done
assignee: []
created_date: '2026-11-20'
labels: [catalog]
dependencies: []
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Add one reviewed starter alongside Hello before importing both larger workspaces.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The root Copier configuration offers both starters and preserves the Hello default.
- [x] #2 Render tests for both choices verify that neither emits files from the other.
- [x] #3 The handbook documents the new starter and its verification command.
<!-- AC:END -->

## Evidence

<!-- SECTION:EVIDENCE:BEGIN -->
- **AC #1**—the root `copier.yml` asks `starter` with choices `hello` and `python-package`, maps the answer through `_subdirectory`, and keeps `hello` as the default, so `copier copy --defaults` still renders Hello.
- **AC #2**—`pixi run --locked tools run smoke` renders both starters and asserts payload isolation: Hello ships only `tools/hello.py` and `hello.yml` and prints `hello world`; the package ships only `pyproject.toml`, `src/`, `tests/`, and `test.yml`, and its unittest suite reports `OK`.
- **AC #3**—the handbook page `docs/content/docs/python-package.mdx` (listed in `meta.json`, linked from the index cards) documents generation and the verification command `python -m unittest discover -s tests`.
<!-- SECTION:EVIDENCE:END -->
