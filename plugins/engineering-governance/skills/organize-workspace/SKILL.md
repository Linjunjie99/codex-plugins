---
name: organize-workspace
description: Inspect and organize a development workspace containing one or more repositories without imposing a fixed hierarchy. Use when creating a workspace, separating company and personal projects, cleaning a multi-project directory, deciding where repositories and local artifacts belong, or reviewing whether an existing workspace layout remains maintainable.
---

# Organize Workspace

Organize from evidence. A workspace is a container for projects and local
artifacts, not a universal framework.

## Workflow

1. Identify the workspace boundary and enumerate repositories, loose source,
   data, environments, generated artifacts, and external mount points.
2. Determine ownership boundaries: company versus personal, source versus
   runtime state, durable repositories versus experiments, and shared versus
   project-specific tools.
3. Read `references/workspace-decision-model.md` and select only the criteria
   relevant to the observed workspace.
4. Preserve a coherent existing layout. Do not reorganize merely to match an
   example.
5. Propose the smallest useful structure and show exact moves, ignores, and
   compatibility consequences before editing.
6. Obtain explicit approval before moving repositories, deleting material,
   changing remote paths, or rewriting tool configuration.
7. After an approved change, verify repository discovery, Git state, tool
   paths, and references from scripts or documentation.

## Design Rules

- Prefer ownership and lifecycle boundaries over technology names.
- Keep repositories self-contained; do not share mutable virtual environments
  or generated build trees across unrelated projects.
- Keep credentials and machine-local runtime state outside source trees.
- Allow small or exploratory workspaces to remain simple.
- Treat directory examples as options, never requirements.
- Do not create empty organizational layers without a present need.
