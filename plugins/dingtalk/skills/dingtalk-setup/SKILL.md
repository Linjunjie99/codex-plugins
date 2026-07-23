---
name: dingtalk-setup
description: Initialize, diagnose, repair, or reconfigure the DingTalk Codex plugin with bundled scripts, including MCP environment checks, user and project dingtalk.toml files, document/report directory markers, and confirmed recipients. Use when the user installs or upgrades the plugin, asks how to configure DingTalk, reports a failed or missing DingTalk MCP, or wants to change workspace defaults.
---

# DingTalk Setup

Complete every safe step available. Use the bundled scripts for setup so this workflow remains available when the DingTalk MCP fails. Pause for DingTalk login, environment configuration, directory preferences, and ambiguous contact matches.

## Initialize

1. Resolve `plugin_root` as two directories above this `SKILL.md`.
2. Run `node <plugin_root>/dist/setup.cjs status`. It reports only whether each environment variable is configured.
3. Ask whether the default paths are acceptable:
   - company root: `~/workspace/10_company`
   - documents: `<company root>/documents`
   - reports: `<company root>/reporting`
4. Run `node <plugin_root>/dist/setup.cjs initialize`. Add `--project-dir`, `--company-root`, `--documents-root`, or `--reports-root` only for user-selected overrides. The command creates local configuration, directories, concise root README markers, and empty recipient lists without starting MCP or storing gateway URLs. It does not copy policies or templates into business directories; those remain in the document and report skills.
5. If an MCP environment variable is missing, follow [references/manual-mcp.md](references/manual-mcp.md), finish all available local setup, and ask the user to restart Codex after configuring all three variables. Do not attempt recipient lookup in the current thread.
6. After restart and only when the `dingtalk` MCP is available, ask who should receive daily, weekly, monthly, and annual reports. Accept a name, mobile number, or DingTalk identifier.
7. Search with `dingtalk_contacts_find`. When matches are ambiguous, show safe identifying details such as name and department and ask the user to choose. Never guess.
8. After the user confirms the matches, run `node <plugin_root>/dist/setup.cjs set-recipients` with one `--user-id` per confirmed organization userId and one `--report-type` per applicable report type. This command only saves confirmed IDs locally.
9. Run `node <plugin_root>/dist/setup.cjs status` again and report remaining missing items.

Use user configuration by default. Use `--project-dir` only when the user explicitly requests project-specific path or recipient overrides.

## MCP Environment

Direct the user to [DingTalk AI Hub MCP](https://aihub.dingtalk.com/#/mcp) to create or enable Contacts, Docs, and Log MCP services. The plugin registers one wrapped `dingtalk` MCP; do not create separate global Codex registrations.

Do not read, migrate, write, retain, or ask the user to paste gateway URLs into chat. Guide the user to configure the three environment variables in the environment that launches Codex, then restart Codex.

The wrapped MCP requires all three upstream services. Missing variables or failed upstream connections make only the MCP fail; plugin skills and setup scripts remain available.

Initialization is complete only when all three MCP environment variables, paths, root README markers, and at least one confirmed report recipient are configured. Documents can be used without recipients; report publishing cannot.
