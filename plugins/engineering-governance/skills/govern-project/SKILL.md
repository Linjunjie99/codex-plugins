---
name: govern-project
description: Establish, audit, or simplify project-specific engineering governance after inspecting the repository's actual type, risk, maturity, and existing conventions. Use for new project setup, repository restructuring, AGENTS.md design, living multi-stage plans, project status management, documentation lifecycle cleanup, stage checkpoints, or preparing a trustworthy initial Git baseline.
---

# Govern Project

Create the rules a project needs, not every rule a project could have. Keep
agent instructions, durable facts, and temporary execution state separate.

## Inspect And Classify

1. Read all applicable `AGENTS.md` files and inspect Git state before editing.
2. Identify the project archetype, ownership model, expected lifetime,
   deployment surface, data sensitivity, external systems, and current
   maturity.
3. Read `references/project-governance-model.md` and select proportionate
   controls. Preserve sound existing conventions.
4. Separate invariants from dynamic status. Do not put changing phase or
   delivery state in `AGENTS.md`.

## Establish Governance

- Put universal personal defaults in global guidance.
- Put repository-specific commands, boundaries, safety rules, and completion
  checks in the repository `AGENTS.md`.
- Use one tracked status document only when the project is long-lived enough
  to benefit from a current operational snapshot.
- Keep requirements, designs, contracts, decisions, and repeatable runbooks
  tracked when they remain useful after implementation.
- Keep multi-stage execution plans under `.codex/plans/` by default and ensure
  they are excluded from Git and container build contexts.
- Do not create a plan file for a small, well-scoped change.

Use `assets/execution-plan-template.md` as a starting point, adapting or
omitting sections that do not help the task.

## Run Multi-stage Work

1. Define the goal, scope, completion conditions, stages, validation, and
   approval gates.
2. Keep the active stage, discoveries, decisions, validation evidence, and
   next action current in the living plan.
3. After a meaningful stage, update code, tests, durable documentation, the
   project status, and the plan before creating a cohesive commit.
4. Move confirmed long-term decisions out of the plan into their owning
   durable artifact.
5. Delete a completed plan after its durable results are preserved. Let issues,
   pull requests, and commits retain history.

## Audit Or Checkpoint

- Find duplicate status, expired relative dates, completed plans in durable
  documentation, generated files, stale snapshots, and ambiguous ownership.
- Present keep, rewrite, move, ignore, and delete sets before destructive work.
- Preserve user files through a recoverable move when their value is unclear.
- Review staged paths and content for secrets or private data without opening
  explicitly protected credential sources.
- Run the project's declared verification and confirm a clean working tree.
- Never deploy, migrate, publish, or perform external writes merely because a
  repository checkpoint was requested.
