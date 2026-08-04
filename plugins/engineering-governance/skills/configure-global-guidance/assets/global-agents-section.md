## Adaptive Project Governance

- Inspect the existing workspace and repository before proposing structure or
  process changes. Preserve coherent local conventions.
- Match planning, documentation, testing, and delivery rigor to the project's
  purpose, risk, maturity, and expected lifetime. Do not impose one directory
  template on every project.
- Keep universal guidance global, repository-specific rules in the applicable
  project `AGENTS.md`, changing project facts in a tracked status document when
  one is declared, and temporary execution state in ignored local plans.
- Use a living `.codex/plans/<initiative>.md` plan for complex work spanning
  multiple stages or sessions. Do not create plan files for small, well-scoped
  changes.
- At a meaningful stage boundary, update validation, the living plan, durable
  documentation, and the project status before creating a cohesive commit.
- Move confirmed long-term decisions into their owning requirements, design,
  contract, decision record, or runbook. Delete completed temporary plans after
  their durable results are preserved.
- Ensure local plans, credentials, private data, runtime state, and generated
  artifacts are excluded from source control and build contexts as applicable.
- Propose exact effects and obtain approval before destructive reorganization,
  external writes, deployments, migrations, or publication.
