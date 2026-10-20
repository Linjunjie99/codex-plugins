---
name: configure-global-guidance
description: Safely inspect, install, or update the versioned engineering-context section in the user's global Codex AGENTS.md while preserving unrelated instructions. Use when setting up Codex on a development machine, synchronizing the shared context and documentation framework, auditing guidance drift, or updating the plugin's canonical global context source.
---

# Configure Global Guidance

Maintain one marked section containing only the cross-project context
framework. Preserve unrelated global guidance.

## Workflow

1. Resolve the global target as `$CODEX_HOME/AGENTS.md` when `CODEX_HOME` is
   set, otherwise `~/.codex/AGENTS.md`.
2. Run `python3 scripts/sync_global_guidance.py check --target <path>`.
3. Report only whether the managed section is current, missing, outdated, or
   malformed. Do not print unrelated global guidance.
4. Before applying, explain that only the
   `engineering-governance` marked section will change.
5. Run `python3 scripts/sync_global_guidance.py apply --target <path>` only
   when the user has explicitly requested configuration or synchronization.
6. Run `check` again and report the result.

The canonical section is `assets/global-agents-section.md`. Edit that source
when changing the framework, then validate the script against a temporary target
before applying it to a real global file.

## Multi-Harness Machines

Each harness reads its own global file (`~/.codex/AGENTS.md`,
`~/.claude/CLAUDE.md`), and each may carry its own `engineering-governance`
managed section. Only write the target passed to the script, never another
harness's file, and do not rewrite one section to match the other's wording.
Per-repository layout is the `maintain-project-context` skill's concern.

## Safety

- Preserve all text outside the managed markers byte-for-byte except for a
  final newline when creating a previously missing section.
- Stop on duplicate, incomplete, or reversed markers.
- Keep project-specific commands, infrastructure boundaries, current status,
  and active plans out of global guidance.
- Keep the managed section focused on context ownership, discoverability, and
  document lifecycle. Detailed setup logic belongs in the other skills.
