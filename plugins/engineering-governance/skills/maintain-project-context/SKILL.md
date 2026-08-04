---
name: maintain-project-context
description: Establish, audit, or simplify a repository's persistent context and documentation architecture. Use for new project setup, AGENTS.md design, project-status creation, documentation indexing, multi-stage plan management, project handoff, documentation cleanup, repository restructuring, or when Codex repeatedly has to rediscover the same project background and current state.
---

# Maintain Project Context

Read `references/project-context-model.md` before designing or auditing a
project. Classify relevant repository information as stable project context,
current status, active execution state, durable knowledge, or history.

## Project Context Map

Produce a map covering:

- repository identity and component or directory ownership;
- project context entry points and active-plan location;
- current-status ownership;
- durable documentation categories and their authoritative documents;
- historical or superseded material;
- local data, credentials, environments, models, outputs, and other
  non-versioned artifacts.

Identify duplicate owners, mixed lifetimes, missing entry points, and documents
that are not discoverable from the context map.

## Resulting Structure

- Keep stable project context and exact repository paths in the project
  `AGENTS.md`.
- Keep the current snapshot in one project-status document when the project
  needs persistent stage tracking.
- Keep active multi-stage working context in an ignored local plan or the
  project's declared shared work tracker.
- Keep confirmed long-term information in its matching durable document.
- Keep historical sequence in Git or the declared work tracker.

Use the templates in `assets/` as section menus. Keep only sections that match
the project's actual structure and lifecycle.
