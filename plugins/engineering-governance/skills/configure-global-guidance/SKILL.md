---
name: configure-global-guidance
description: Safely inspect, install, or update the versioned engineering-governance section in the user's global Codex AGENTS.md while preserving unrelated instructions. Use when setting up Codex on a development machine, synchronizing global multi-stage workflow guidance, auditing guidance drift, or updating the engineering-governance plugin's global policy source.
---

# Configure Global Guidance

Maintain one marked section in the global guidance file. Never replace the
entire file and never treat plugin installation alone as authorization to
change user configuration.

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
when changing policy, then validate the script against a temporary target
before applying it to a real global file.

## Safety

- Preserve all text outside the managed markers byte-for-byte except for a
  final newline when creating a previously missing section.
- Stop on duplicate, incomplete, or reversed markers.
- Do not add project-specific commands, directory layouts, infrastructure, or
  current status to global guidance.
- Keep global rules concise; detailed, context-dependent decisions belong in
  the other skills or project-level `AGENTS.md` files.
