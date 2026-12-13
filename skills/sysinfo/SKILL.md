---
name: sysinfo
description: Use when checking hardware, disk space, or development tool paths across Windows, WSL, and Linux.
---

# System information

Run `uv run --no-project python scripts/sysinfo.py <section>...` from this skill's directory.

- `machine` for OS, hardware, and WSL details.
- `paths` for uv, Pixi, Cargo, and Bun installation and cache directories.
- `disk` for disk usage, Windows file systems, and Developer Mode.

Check the target filesystem directly when working with mounted storage.

Convert paths with `cygpath` or `wslpath` when crossing Windows, Git Bash, and WSL.
