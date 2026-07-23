---
name: dev-env
description: Configure, maintain, and diagnose the personal root-only Ubuntu WSL development environment under /root. Use for installing or upgrading tools, choosing package and runtime owners, managing apt, NodeSource, npm, Conda, pipx, Docker, project dependencies, PATH configuration, duplicate executables, or environment health checks.
---

# Dev Environment

Manage this personal Ubuntu WSL environment with one owner and one canonical location for each class of software. Assume the active Linux user is `root` and the home directory is `/root`.

## Management Framework

1. Read the task and project conventions before changing the environment.
2. Inspect the active executable, version, PATH, and current package owner.
3. Choose the canonical owner and location from the ownership matrix.
4. Install only what the task needs. Do not introduce large stacks or another runtime manager speculatively.
5. Keep system, global CLI, project, and service dependencies in their own layers.
6. Verify the selected executable, version, owner, and PATH after a change.
7. Explain which manager owns every newly installed or migrated tool.

Prefer correcting ownership and PATH over blindly reinstalling. Keep foundational build dependencies that installed tools or native package builds naturally require.

## Ownership Matrix

| Software | Owner | Canonical location |
| --- | --- | --- |
| OS tools and libraries | apt | `/usr`, `/lib` |
| Node.js, npm, npx, corepack | apt/NodeSource `nodejs` | `/usr/bin`, `/usr/lib/node_modules` |
| Selected global Node CLIs | npm | `/usr/local/bin`, `/usr/local/lib/node_modules` |
| Project Node dependencies | Project package manager | `<project>/node_modules` |
| Project Python and dependencies | Conda plus project pip | `/root/miniforge3/envs/<name>` |
| Global Python CLIs | pipx | `/root/.local/bin`, `/root/.local/share/pipx` |
| Isolated services | Docker | Docker-managed storage |

Do not manage the same executable through multiple owners. Do not remove a system path until its owner has been identified.

## System Layer

Use apt for OS tools, stable command-line utilities, Docker Engine and Compose, and foundational build tools.

```bash
apt-get update
apt-get install -y <packages>
```

Do not replace apt-managed components with ad hoc binaries. Do not remove compilers or build packages merely because they are not directly invoked by the current project.

## Python Layer

Keep `/usr/bin/python3` and `/usr/bin/pip3` under apt ownership. Do not install project dependencies with system `pip3`.

Use one dedicated Conda environment for each non-trivial Python project. Check the project metadata for its required Python version, activate the environment, and install through its interpreter:

```bash
conda create -n <project-name> python=<required-version>
conda activate <project-name>
python -m pip install -r requirements.txt
```

Keep Conda base from auto-activating. Use pipx for global Python CLIs. `uvx` is suitable for quick isolated tool execution, but it does not replace the project's chosen environment policy.

## Node Layer

Keep Node.js, npm, npx, and corepack in the NodeSource apt `nodejs` package. Upgrade the runtime with apt. Do not install npm separately, run `npm install -g npm`, create another Node tree, or manually remove system npm files.

Keep Linux-side global npm CLIs under the single `/usr/local` prefix. Use project-local dependencies for applications and frontends.

```bash
npm prefix -g
npm --prefix /usr/local install --global <package>@<version>
```

The Codex CLI is `@openai/codex` under `/usr/local`. After upgrading Node.js, confirm that npm still uses that prefix before installing or upgrading global CLIs.

Introduce a Node version manager only when a project genuinely needs multiple Node versions. If introducing one, review the absolute npm prefix in `/root/.npmrc` because version managers normally maintain separate global package trees.

## Service Layer

Use Docker for databases, queues, application dependencies, and complex or reproducible services. Keep service dependencies out of system and project runtimes. Docker runs directly in this root-only WSL environment with systemd enabled.

## Resolve Conflicts

When a command behaves unexpectedly, inspect resolution before changing installations:

```bash
type -a <command>
<command> --version
echo "$PATH"
```

Use the relevant package manager to establish ownership. For files under `/usr`, check `dpkg -S <path>` before removal. For npm conflicts, inspect both global prefixes:

```bash
npm --prefix /usr/local list --global --depth=0
npm --prefix /usr list --global --depth=0
```

Migrate a user-installed duplicate to its canonical location before uninstalling the old copy. Never uninstall a path owned by apt.

Persistent shell configuration must add each directory at most once. Keep `/root/.local/bin` for pipx and rely on the system PATH for `/usr/local/bin` and `/usr/bin`. Do not persist temporary Codex vendor or wrapper paths.

WSL normally appends Windows PATH entries for interoperability. When tracing an unexpected command or path, remember that entries under `/mnt/c/...` may come from Windows-side configuration and should be investigated there.

## Scope Boundaries

- Do not proactively install CUDA, ML frameworks, mobile SDKs, databases, large toolchains, or app-specific stacks.
- Do not change language or runtime managers without a task-specific need.
- Keep edits scoped to the current task and project conventions.
- Use bash in WSL, `rg` for text search, and `fd` or `fdfind` for file search.

## Environment Check

Run the relevant parts of this check after changing Node.js, npm, Conda, or persistent PATH configuration:

```bash
type -a node npm npx codex happy python3 pipx uv
node --version
npm --version
npm prefix -g
npm --prefix /usr/local list --global --depth=0
npm --prefix /usr list --global --depth=0
readlink -f "$(command -v codex)"
conda env list
pipx list
```

The environment is organized when system Node tools resolve from `/usr`, selected npm CLIs from `/usr/local`, pipx applications from `/root/.local/bin`, and project Python commands from the active Conda environment. Report missing optional commands separately from ownership conflicts.
