# codex-plugins

Personal Codex plugin marketplace for TU.

## Plugins

- `slides`: creates browser-based HTML slide presentations with modular slide files, layout templates, themes, and page-by-page navigation.
- `dingtalk`: manages DingTalk contacts, online documents, and confirmed work-report publishing from local Markdown.
- `dev-env`: keeps tools, runtimes, package ownership, mirrors, and PATH organized in the personal macOS or Ubuntu WSL environment.
- `engineering-governance`: establishes a durable context architecture for
  workspace navigation, project instructions, current status, active plans,
  and long-lived documentation.

## Use Published Plugins

On a machine that consumes released plugins, register the private GitHub
marketplace and install the required plugin:

```bash
codex plugin marketplace add \
  git@github.com:Linjunjie99/codex-plugins.git \
  --ref main
codex plugin add slides@codex-plugins
codex plugin add dingtalk@codex-plugins
codex plugin add dev-env@codex-plugins
codex plugin add engineering-governance@codex-plugins
```

To receive a later release:

```bash
codex plugin marketplace upgrade codex-plugins
codex plugin add dingtalk@codex-plugins
```

Start a new Codex thread after installing or updating. Existing threads retain
the skills and MCP tools loaded when they started.

## Develop Plugins Locally

Development uses a feature/fix branch and a local marketplace pointing at this
repository. Do not register the local checkout and GitHub source concurrently
in the same Codex installation.

```bash
git switch -c feature/<plugin>-<change>
codex plugin marketplace remove codex-plugins
codex plugin marketplace add /absolute/path/to/codex-plugins
codex plugin add <plugin-name>@codex-plugins
```

See [DEVELOPMENT.md](DEVELOPMENT.md) for the required build, validation,
cachebuster, reinstall, new-thread, and release workflow. Agents working in
this repository must also follow [AGENTS.md](AGENTS.md).

## Repository layout

```text
scripts/{check_portability,validate_plugins,update_cachebuster}.py
tests/
.agents/plugins/marketplace.json
AGENTS.md
DEVELOPMENT.md
plugins/slides/.codex-plugin/plugin.json
plugins/slides/skills/slides/SKILL.md
plugins/dingtalk/.codex-plugin/plugin.json
plugins/dingtalk/skills/
plugins/dev-env/.codex-plugin/plugin.json
plugins/dev-env/skills/dev-env/{SKILL.md,references/,scripts/}
plugins/dev-env/tests/
plugins/engineering-governance/.codex-plugin/plugin.json
plugins/engineering-governance/skills/
```
