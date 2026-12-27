"""Link this checkout's global instructions and skills into the agent homes."""

import argparse
from collections.abc import Iterator
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CLAUDE_IMPORT = "@~/.agents/AGENTS.md"


def link(path: Path, target: Path, *, check: bool = False) -> str:
    if path.is_symlink() and path.resolve() == target.resolve():
        return "ok"
    if path.exists() or path.is_symlink():
        return "conflict"
    if check:
        return "missing"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.symlink_to(target, target_is_directory=target.is_dir())
    return "linked"


def claude_import(path: Path, *, check: bool = False) -> str:
    if path.is_file():
        if path.read_text(encoding="utf-8").rstrip("\n") == CLAUDE_IMPORT:
            return "ok"
        return "conflict"
    if path.exists() or path.is_symlink():
        return "conflict"
    if check:
        return "missing"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"{CLAUDE_IMPORT}\n", newline="\n")
    return "created"


def points_to(path: Path, target: Path) -> bool:
    """Compare the immediate destination without following another skill link."""
    if not path.is_symlink():
        return False
    dest = path.parent / path.readlink()
    return (
        dest.name == target.name
        and target.parent.is_dir()
        and dest.parent.is_dir()
        and dest.parent.samefile(target.parent)
    )


def stale_links(directory: Path, shared: Path, source: Path) -> Iterator[Path]:
    if not directory.is_dir():
        return
    for path in sorted(directory.iterdir()):
        target = source / path.name
        if target.exists() or target.is_symlink():
            continue
        alias = shared / path.name
        if points_to(path, target) or (
            directory != shared and points_to(path, alias) and points_to(alias, target)
        ):
            yield path


def skills(home: Path, source: Path, *, check: bool) -> Iterator[tuple[str, Path]]:
    shared = home / ".agents" / "skills"
    claude = home / ".claude" / "skills"
    for target in sorted(source.iterdir()):
        if not (target / "SKILL.md").is_file():
            continue
        path = shared / target.name
        status = link(path, target, check=check)
        yield status, path
        if status != "conflict":
            alias = claude / target.name
            yield link(alias, path, check=check), alias

    # Check Claude's links while the shared links still identify their owner.
    for directory in (claude, shared):
        for path in stale_links(directory, shared, source):
            if not check:
                path.unlink()
            yield "stale" if check else "removed", path


def sync(home: Path, *, check: bool = False) -> int:
    shared = home / ".agents" / "AGENTS.md"
    results = [(link(shared, REPO / "global" / "AGENTS.md", check=check), shared)]
    for folder in (".gemini", ".codex", ".pi/agent"):
        path = home / folder / "AGENTS.md"
        results.append((link(path, shared, check=check), path))
    path = home / ".claude" / "CLAUDE.md"
    results.append((claude_import(path, check=check), path))
    results.extend(skills(home, REPO / "skills", check=check))
    for status, path in results:
        print(f"{status:8} {path}")
    return int(any(status in {"missing", "conflict", "stale"} for status, _ in results))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Report differences without writing files."
    )
    raise SystemExit(sync(Path.home(), check=parser.parse_args().check))
