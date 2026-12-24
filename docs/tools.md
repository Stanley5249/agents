# Favorite tools

Command-line tools I find useful. Each machine can have a different set, so check with `command -v` before using one, and ask before installing it.

## Everyday commands

| Tool | Use it to | Install |
| --- | --- | --- |
| [ripgrep](https://github.com/BurntSushi/ripgrep) | Search text | `pixi global install ripgrep` |
| [fd](https://github.com/sharkdp/fd) | Find files | `pixi global install fd-find` |
| [jq](https://jqlang.org/) | Read and change JSON | `pixi global install jq` |
| [bat](https://github.com/sharkdp/bat) | Read files with highlighting | `pixi global install bat` |
| [bottom](https://github.com/ClementTsang/bottom) | Watch CPU, memory, disks, and processes | `pixi global install bottom` |
| [agent-browser](https://github.com/vercel-labs/agent-browser) | Control a browser from the shell | `bun install -g agent-browser` |

## Projects

| Tool | Use it to | Install |
| --- | --- | --- |
| [just](https://github.com/casey/just) | Run project tasks | `pixi global install just` |
| [GitHub CLI](https://cli.github.com/) | Work with GitHub | `pixi global install gh` |
| [git-cliff](https://git-cliff.org/) | Generate changelogs | `pixi global install git-cliff` |
| [actionlint](https://github.com/rhysd/actionlint) | Check GitHub Actions workflows | `pixi global install actionlint` |
| [Pyrefly](https://pyrefly.org/) | Check Python types outside a project | `pixi global install pyrefly` |
| [rattler-build](https://rattler.build/) | Build conda packages | `pixi global install rattler-build` |

## Rust

| Tool | Use it to | Install |
| --- | --- | --- |
| [cargo-nextest](https://nexte.st/) | Run tests | `pixi global install cargo-nextest` |
| [cargo-llvm-cov](https://github.com/taiki-e/cargo-llvm-cov) | Measure test coverage | `pixi global install cargo-llvm-cov` |
| [cargo-deny](https://embarkstudios.github.io/cargo-deny/) | Check licenses and advisories | `pixi global install cargo-deny` |
| [cargo-sweep](https://github.com/holmgr/cargo-sweep) | Delete old build outputs | `pixi global install cargo-sweep` |
| [cargo-binstall](https://github.com/cargo-bins/cargo-binstall) | Install Rust tools without compiling | `cargo install cargo-binstall` |

## Models

| Tool | Use it to | Install |
| --- | --- | --- |
| [hf](https://huggingface.co/docs/huggingface_hub/guides/cli) | Download models into the shared cache | `uv tool install hf` |
