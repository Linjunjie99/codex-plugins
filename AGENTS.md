# Codex Plugin Repository Guidance

This repository is a private Codex plugin marketplace. Treat the GitHub `main`
branch as the published catalog and a local checkout as the development source.

## Source And Branch Rules

- Never develop a plugin directly on `main`. Create or reuse a focused branch
  such as `feature/<plugin>-<change>` or `fix/<plugin>-<issue>`.
- Do not commit, merge, tag, or push unless the user asks for that Git action.
- On the development machine, `codex-plugins` must be registered as a local
  marketplace pointing at this repository root.
- On consumer machines, `codex-plugins` must be registered from the private
  GitHub repository and track `main`.
- Do not register both the local checkout and GitHub repository as separate
  copies of this marketplace on the same Codex installation. The marketplace
  name is `codex-plugins` in both modes; switch the configured source instead.
- Use `codex plugin marketplace add/remove/upgrade` to manage marketplace
  configuration. Do not hand-edit `~/.codex/config.toml` for routine switching.

## Marketplace Manifest Rules

- `.agents/plugins/marketplace.json` is the published catalog.
- Change it only when adding, removing, renaming, relocating, or changing the
  policy/category of a plugin. Ordinary plugin code and version updates do not
  require a marketplace entry change.
- Plugin source paths stay local and relative to the marketplace root:
  `./plugins/<plugin-name>`.
- A plugin directory name must match the `name` in its
  `.codex-plugin/plugin.json`.

## Portability Rules

Plugins and repository docs must work on any machine and for any user. A
change that only works for one user name, home directory, operating system, or
Homebrew prefix is a bug.

- Never hard-code an absolute home path. Use `~` or `$HOME` in docs, and
  `Path.home()` / `os.homedir()` in code.
- Never ship a machine-specific default, such as a company directory, a proxy
  port, or a local tool path. When a value differs per machine, read it from
  user configuration written by a setup step, and fail with a pointer to that
  setup when it is missing.
- Resolve tool locations at runtime (`brew --prefix`, `command -v`) instead of
  assuming `/opt/homebrew`, `/usr/local`, or `/root`.
- Keep machine-local configuration outside the repository, so it never needs
  a `.gitignore` entry and survives reinstalls.
- Tests must not read or write real user configuration; point them at
  temporary files.
- Development tooling lives in this repository (`scripts/`), never in one
  machine's Codex installation.
- `python3 scripts/check_portability.py` scans tracked files for absolute home
  paths. Mark a line `portability: allow` only when the absolute path is
  itself the subject, such as a test fixture.

## Multi-Harness Rules

A machine may run both Codex and Claude Code, and a repository may be worked on
from either. A Codex skill must not fight the Claude Code plugin over the same
file.

- Global guidance is per-harness: a Codex skill writes only
  `~/.codex/AGENTS.md`, never `~/.claude/CLAUDE.md`. Both may carry an
  `engineering-governance` managed section.
- Project context has exactly one owner per repository: `AGENTS.md`, shared by
  every harness. `CLAUDE.md` contains only `@AGENTS.md` and optional Claude
  Code-only notes. Write shared content in harness-neutral terms.
- Active plans live in `.agents/plans/`; `.codex/plans` and `.claude/plans` are
  local symlinks to it. Create them with
  `plugins/engineering-governance/skills/maintain-project-context/scripts/link_plans.py`.

## Required Development Loop

Before editing, confirm the current branch is not `main` and confirm the
configured `codex-plugins` marketplace source is this repository root.

For a Node-based plugin, run its declared build and test commands. For
`plugins/dingtalk`, the baseline is:

```bash
cd plugins/dingtalk
npm ci
npm test
npm run build
npm run check
```

Run the repository checks and Python tests. Scripts and tests must run on the
stock macOS `/usr/bin/python3` (3.9), so they use only the standard library:

```bash
python3 scripts/check_portability.py
python3 scripts/validate_plugins.py
python3 -m unittest discover -s tests -v
for p in dev-env engineering-governance; do
  (cd plugins/$p && python3 -m unittest discover -s tests -v)
done
```

`scripts/validate_plugins.py [<plugin-name> ...]` checks the marketplace
entries, each `.codex-plugin/plugin.json`, skill frontmatter, and relative
links in skills.

When the installed Codex plugin must be refreshed for integration testing, use
the cachebuster helper. Do not manually invent repeated version suffixes:

```bash
python3 scripts/update_cachebuster.py <plugin-name>
codex plugin add <plugin-name>@codex-plugins
```

`codex plugin add` installs a copy under the Codex plugin cache. Editing the
working tree does not update that installed copy. The cachebuster changes the
manifest version to one unique local version so reinstalling cannot select a
stale version. The helper replaces the existing `+codex.*` suffix instead of
appending multiple suffixes.

After reinstalling, tell the user to start a new Codex thread. The current
thread keeps the skills and MCP tools loaded when it started, so it cannot be
used as proof that a newly installed plugin definition was picked up. The
current thread may still run filesystem validation, builds, and unit tests.

## Release Rules

Before release:

- Replace the local cachebuster version with the intended semantic version
  (`python3 scripts/update_cachebuster.py <plugin-name> --clear`).
- Keep related package and plugin manifest versions synchronized where
  applicable.
- Rebuild generated runtime files such as `dist/` and commit those required by
  the plugin. Never commit `node_modules/`.
- Run plugin tests, build checks, `scripts/validate_plugins.py`,
  `scripts/check_portability.py`, `git diff --check`, and a staged diff
  review.
- Verify no tokens, credential-bearing MCP URLs, `.env` files, or local user
  configuration are included.

Merge or push to `main` only after those checks pass. On a consumer machine,
refresh and reinstall with:

```bash
codex plugin marketplace upgrade codex-plugins
codex plugin add <plugin-name>@codex-plugins
```

Then start a new Codex thread.

See `DEVELOPMENT.md` for the complete setup, source-switching, testing, and
release workflow.
