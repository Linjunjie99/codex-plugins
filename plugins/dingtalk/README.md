# DingTalk for Codex

This plugin keeps local Markdown as the source of truth while connecting Codex to DingTalk contacts, documents, and work reports.

## Setup

Expose the three existing DingTalk MCP gateway URLs as secrets in the Codex environment:

```bash
export DINGTALK_CONTACTS_MCP_URL='https://mcp-gw.dingtalk.com/...'
export DINGTALK_DOCS_MCP_URL='https://mcp-gw.dingtalk.com/...'
export DINGTALK_LOG_MCP_URL='https://mcp-gw.dingtalk.com/...'
```

Do not commit these URLs. Each includes a credential. Rotate URLs that have been copied into logs or source files.

Run the `$dingtalk-setup` skill for guided initialization. Setup uses local scripts and remains available even when the DingTalk MCP cannot start. It creates the directory structure and concise README markers, identifies steps that require DingTalk login, and configures recipients after MCP is connected. Document and report policies and templates remain bundled with their skills; setup does not copy them into business directories. The equivalent local commands are:

```bash
node dist/setup.cjs status
node dist/setup.cjs initialize --documents-root ~/workspace/<company>/documents --reports-root ~/workspace/<company>/reporting
node dist/setup.cjs set-recipients --user-id <verified-id> --report-type weekly
node dist/doctor.cjs
```

## Configuration

| What | Where | In Git |
| --- | --- | --- |
| Directories, recipients, default document target | `~/.config/dingtalk/config.toml`, one per machine | No; it lives outside every repository |
| MCP gateway URLs (credentials) | `DINGTALK_*_MCP_URL` environment variables | No |
| Document and report content | The configured directories | Decided by the repository that owns them |

The Codex and Claude Code DingTalk plugins read the same file; neither imports from the other. There are no built-in directories: until setup writes `documents_root` and `reports_root`, the document and report tools ask for setup instead of guessing. Paths under the home directory are stored as `~/...`, so one file reads the same on macOS and WSL.

Developing the plugin and running the installed copy use the same file, so reinstalling or switching branches never touches it. Tests point `DINGTALK_CONFIG` at a temporary file and never read the real one.

Older versions used `~/.codex/dingtalk.toml`, `~/.claude/dingtalk.toml`, and project `.codex/` or `.claude/` overrides. They are no longer read; `doctor.cjs` lists any that remain so they can be deleted.

MCP gateway URLs are read only from the three environment variables above. They can be obtained from <https://aihub.dingtalk.com/#/mcp>. The plugin never migrates or stores them. Restart Codex after configuring the environment. The single wrapped `dingtalk` MCP connects all three upstream services before exposing business tools and fails to start if any service is missing or unreachable; plugin skills and setup scripts still load independently.

## Safety model

Document writes use a prepare/confirm/push workflow. After Codex completes a new local draft or revision, the document skill prepares it and shows a fixed synchronization summary before asking for confirmation. A first push creates a DingTalk document; later pushes overwrite the same managed `node_id` after checking remote state. Pulled documents default to reference-only.

Report publication uses a separate prepare/confirm/publish workflow. After Codex completes a new report draft or revision, the report skill prepares it, resolves and verifies the effective recipients, and shows the complete publication summary before asking for confirmation. Daily, weekly, monthly, and annual reports use DingTalk's blank-log template so the local Markdown body stays in one content field. The official Log MCP cannot set the report name, so rename the default blank-log title manually in DingTalk after publishing. Published reports cannot be updated through the available MCP; edit one manually in DingTalk, or manually delete it and mark that deletion locally before preparing a replacement.

The workflow MCP never scans or automatically synchronizes directories, and the plugin does not install lifecycle hooks. Preparation is a read-only review step initiated by the document and report skills.

## Development

```bash
npm test
npm run build
npm run check
```
