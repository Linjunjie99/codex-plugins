# Workspace Decision Model

Use only the dimensions that affect the observed workspace.

## Boundaries

- Ownership: company, personal, client, open source.
- Lifecycle: durable product, reusable tool, experiment, disposable scratch.
- State: source, private data, environment, build output, deployment state.
- Access: local only, shared repository, remote runtime host, mounted storage.

## Selection Heuristics

- Separate content when ownership, access control, backup, or retention differs.
- Keep content together when separation would add navigation without clarifying
  ownership or lifecycle.
- Prefer one repository per independently versioned product unless an existing
  monorepo has meaningful shared contracts and coordinated releases.
- Keep experiments close to their owning project when they directly support it;
  otherwise use a distinct experiments area with an explicit retention policy.
- Do not place credentials, mutable environments, datasets, models, or outputs
  in a shared source directory merely for convenience.

## Example Shapes

These are examples, not targets:

```text
workspace/company/<project>
workspace/personal/<project>
workspace/experiments/<topic>
```

A flat workspace is preferable when it contains only a few clearly named
repositories and no ownership conflict.
