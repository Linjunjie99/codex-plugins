# MCP Environment Configuration

Obtain the three gateway URLs from <https://aihub.dingtalk.com/#/mcp>. Use the DingTalk account that should own document and report operations.

Configure these variables in the environment that launches Codex:

```bash
export DINGTALK_CONTACTS_MCP_URL='contacts gateway URL'
export DINGTALK_DOCS_MCP_URL='docs gateway URL'
export DINGTALK_LOG_MCP_URL='log gateway URL'
```

The exact persistent environment mechanism depends on how Codex is launched. A terminal-launched Codex can inherit variables from the shell profile. A desktop launcher must receive them through its operating-system or launcher environment configuration.

Do not paste the URLs into chat, write them into `~/.config/dingtalk/config.toml`, or commit them. Restart Codex after setting the variables. Separate global `mcp_servers.dingtalk-*` registrations are unnecessary because the plugin provides one wrapped `dingtalk` MCP. That MCP intentionally fails to start until all three variables are configured and their upstream services are reachable; setup remains available through the plugin skill and bundled scripts.
