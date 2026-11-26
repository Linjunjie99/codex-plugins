# Plugin Development And Release

This repository uses one marketplace identity, `codex-plugins`, with two
mutually exclusive source modes.

| Machine role | Marketplace source | Purpose |
| --- | --- | --- |
| Development machine | Local repository root | Test uncommitted branch changes |
| Consumer machine | Private GitHub repository, `main` | Install published changes only |

Do not configure both sources as separate marketplaces on the same Codex
installation. They contain the same marketplace name and plugin identities,
and parallel registrations make it easy to install or test the wrong copy.

## Mental Model

There are four different states:

1. **Working tree**: files currently being edited on a feature or fix branch.
2. **Marketplace source**: the local directory or Git snapshot used to discover
   available plugins.
3. **Installed plugin cache**: the copy installed by `codex plugin add`, stored
   under `~/.codex/plugins/cache/<marketplace>/<plugin>/<version>`.
4. **Thread-loaded definitions**: the skills and MCP tools loaded when a Codex
   thread starts.

These states do not update each other automatically. In local development the
normal propagation path is:

```text
working tree
  -> update cachebuster
  -> codex plugin add
  -> installed plugin cache
  -> start a new thread
  -> updated skills and MCP tools are available
```

## Development Machine Setup

Clone the repository and create a development branch:

```bash
git clone git@github.com:Linjunjie99/codex-plugins.git
cd codex-plugins
git switch -c feature/<plugin>-<change>
```

If `codex-plugins` is currently registered from GitHub, switch it to the local
checkout. Run these commands from the environment that will use the
marketplace, so the stored local path is native to it:

```bash
codex plugin marketplace remove codex-plugins
codex plugin marketplace add /absolute/path/to/codex-plugins
codex plugin add <plugin-name>@codex-plugins
```

The top-level name in `.agents/plugins/marketplace.json` remains
`codex-plugins`; switching source does not require another manifest.

Do not hand-edit `~/.codex/config.toml` for this switch. A correctly configured
development entry has `source_type = "local"` and its source is the repository
root. `codex plugin marketplace upgrade` is only for Git sources and is not
part of the local development loop.

## Local Development Loop

Make changes on the feature/fix branch. Run the plugin's own tests and build.
For DingTalk:

```bash
cd plugins/dingtalk
npm ci
npm test
npm run build
npm run check
cd ../..
```

Run the repository checks and Python tests:

```bash
python3 scripts/check_portability.py
python3 scripts/validate_plugins.py
python3 -m unittest discover -s tests -v
for p in dev-env engineering-governance; do
  (cd plugins/$p && python3 -m unittest discover -s tests -v)
done
```

`scripts/validate_plugins.py` checks the marketplace entries, each
`.codex-plugin/plugin.json`, skill frontmatter, and relative links in skills.
`scripts/check_portability.py` fails on absolute home paths, such as a
macOS, Linux, or root home directory, in tracked files; see "Portability
Rules" in `AGENTS.md`. Both use only the Python standard library
and need nothing from a particular Codex installation.

Unit tests and validation read the working tree directly. They do not require
reinstalling the plugin.

### Refresh The Installed Plugin

Reinstall only when testing the plugin through Codex itself:

```bash
python3 scripts/update_cachebuster.py dingtalk
codex plugin add dingtalk@codex-plugins
```

The helper turns a version such as `0.1.0` into a timestamped local version
such as `0.1.0+codex.20260711035413`. The stable contract is a single
`+codex.<cachebuster>` suffix; the helper's exact generated token may evolve.
Re-running it replaces the previous `+codex.*` suffix. Do not increment
semantic versions merely to invalidate the local cache.

`codex plugin add` copies the selected version into the Codex plugin cache. It
does not hot-link the installed plugin to the working tree. Without a new
cachebuster and reinstall, Codex may continue using the previous cached copy.

### Start A New Thread

After reinstalling, start a new Codex thread before integration testing.

A thread retains the skills and MCP tool definitions loaded at thread start.
Reinstalling changes the cache on disk but does not replace definitions already
loaded into the current thread. Therefore:

- Use the current thread for edits, builds, unit tests, and cache inspection.
- Use a new thread to verify skill discovery, prompts, MCP startup, and tool
  behavior from the newly installed plugin.

For DingTalk, keep credential-bearing MCP gateway URLs in environment variables
as documented in `plugins/dingtalk/README.md`. Never add them to the repository.
Use read-only or non-destructive integration checks before testing write flows.

## Release Workflow

Treat `main` as the published channel. Feature and fix branches are not
consumed by other machines.

1. Replace the development cachebuster with the intended release version in
   `.codex-plugin/plugin.json` (`python3 scripts/update_cachebuster.py
   <plugin-name> --clear` strips the suffix).
2. Keep `package.json` and the plugin manifest version aligned when the plugin
   has both.
3. Build generated runtime artifacts.
4. Run all tests and validation.
5. Review tracked files and staged content for credentials and local config.
6. Merge the reviewed branch into `main` and push.
7. Optionally tag the plugin release, for example `dingtalk-v0.1.0`.

For DingTalk, the release checks are:

```bash
cd plugins/dingtalk
npm ci
npm test
npm run build
npm run check
cd ../..

python3 scripts/check_portability.py
python3 scripts/validate_plugins.py
python3 -m unittest discover -s tests
git diff --check
git status --short
git diff --cached
```

`dist/` is part of the installable runtime and should be committed when its
source changes. `node_modules/` and secret-bearing local configuration must not
be committed.

The marketplace manifest normally does not change for a code release. Update
`.agents/plugins/marketplace.json` only for catalog membership, plugin path,
category, or policy changes.

## Consumer Machine Setup And Updates

For a private GitHub repository, configure Git/SSH authentication on each
consumer machine, then register the published marketplace:

```bash
codex plugin marketplace add \
  git@github.com:Linjunjie99/codex-plugins.git \
  --ref main
codex plugin add <plugin-name>@codex-plugins
```

To consume a later release:

```bash
codex plugin marketplace upgrade codex-plugins
codex plugin add <plugin-name>@codex-plugins
```

The upgrade refreshes the Git marketplace snapshot. The add command refreshes
the installed plugin cache. Start a new thread after both commands.

## Switching A Development Machine Back To GitHub

This is rarely needed, but it is the inverse of local setup:

```bash
codex plugin marketplace remove codex-plugins
codex plugin marketplace add \
  git@github.com:Linjunjie99/codex-plugins.git \
  --ref main
codex plugin marketplace upgrade codex-plugins
codex plugin add <plugin-name>@codex-plugins
```

Start a new thread after reinstalling.

## Machine Boundaries

Register a local marketplace from the environment that will use it, so the
stored path is native there. A Windows path is not a WSL path, and a path on
one machine means nothing on another. Use the Git marketplace when the same
published source must work across machines or environments.

If plugin listing fails because global Codex configuration contains local
marketplace paths from another environment, treat that as a host
configuration issue; do not rewrite marketplace manifests or register
duplicate plugin sources to work around it.
