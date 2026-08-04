# Project Governance Model

## Classify Before Standardizing

Consider:

- Artifact: script, library, service, application, monorepo, data or ML project,
  infrastructure definition, documentation.
- Lifetime: one-off, exploratory, maintained, production.
- Ownership: individual, team, multiple teams.
- Risk: private data, money, external writes, production availability,
  irreversible operations.
- Delivery: local execution, package, container, remote job, hosted service.

Increase governance only where these dimensions justify it.

## Information Ownership

| Information | Default owner |
| --- | --- |
| Universal personal behavior | Global `AGENTS.md` |
| Repository commands and invariants | Project `AGENTS.md` |
| Current project facts | One tracked status document when useful |
| Multi-stage execution state | Ignored `.codex/plans/` file |
| Stable intent and architecture | Requirements, design, contracts, decisions |
| Repeatable operations | Runbooks |
| Change history | Git commits, issues, pull requests |
| Data, credentials, runtime output | External or ignored storage |

Avoid restating the same fact across several owners.

## Proportionate Outcomes

- One-off script: a clear entry point and dependency declaration may be enough.
- Exploratory analysis: preserve reproducibility and data provenance without
  pretending the work is a production service.
- Maintained library or service: add stable package boundaries, tests, release
  rules, and operational ownership as required.
- Monorepo: organize by deployable or ownership boundary; do not turn every
  shared helper into a package.
- Data or ML system: separate source, versioned configuration, datasets,
  models, outputs, and online runtime responsibilities.

No archetype requires a directory solely because another project has it.
