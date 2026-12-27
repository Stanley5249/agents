from os.path import samestat
from pathlib import Path

from link import CLAUDE_IMPORT, REPO, claude_import, link, skills, sync


def test_link_creates_then_keeps_the_link(tmp_path: Path) -> None:
    target = tmp_path / "target.md"
    target.touch()
    path = tmp_path / "home" / "AGENTS.md"
    assert link(path, target) == "linked"
    assert link(path, target) == "ok"
    assert path.resolve() == target.resolve()


def test_link_leaves_an_existing_file_alone(tmp_path: Path) -> None:
    path = tmp_path / "AGENTS.md"
    path.write_text("local", newline="\n")
    assert link(path, tmp_path / "target.md") == "conflict"
    assert path.read_text() == "local"


def test_claude_import_creates_then_keeps_the_import(tmp_path: Path) -> None:
    path = tmp_path / ".claude" / "CLAUDE.md"
    assert claude_import(path) == "created"
    assert path.read_text() == f"{CLAUDE_IMPORT}\n"
    assert claude_import(path) == "ok"


def test_claude_import_leaves_existing_instructions_alone(tmp_path: Path) -> None:
    path = tmp_path / "CLAUDE.md"
    text = f"<!-- {CLAUDE_IMPORT} -->\nKeep my instructions.\n"
    path.write_text(text, encoding="utf-8", newline="\n")
    assert claude_import(path) == "conflict"
    assert path.read_text() == text


def test_check_does_not_create_files_and_passes_after_sync(tmp_path: Path) -> None:
    assert sync(tmp_path, check=True) == 1
    assert not list(tmp_path.iterdir())
    assert sync(tmp_path) == 0
    assert sync(tmp_path, check=True) == 0
    path = tmp_path / ".gemini" / "AGENTS.md"
    shared = tmp_path / ".agents" / "AGENTS.md"
    # On Windows, readlink() may add a \\?\ prefix, so compare the files.
    assert samestat(path.readlink().lstat(), shared.lstat())
    assert path.resolve() == REPO / "global" / "AGENTS.md"
    assert (tmp_path / ".claude/skills/coding").resolve() == REPO / "skills/coding"


def test_rename_removes_only_managed_links(tmp_path: Path) -> None:
    source = tmp_path / "skills"
    old = source / "old"
    old.mkdir(parents=True)
    (old / "SKILL.md").touch()
    shared = tmp_path / ".agents/skills"
    claude = tmp_path / ".claude/skills"
    list(skills(tmp_path, source, check=False))
    other = shared / "other"
    other.symlink_to(tmp_path / "external/other", target_is_directory=True)
    old.rename(source / "new")
    stale = {shared / "old", claude / "old"}
    report = list(skills(tmp_path, source, check=True))
    assert {path for status, path in report if status == "stale"} == stale
    assert all(path.is_symlink() for path in stale)
    assert not (shared / "new").is_symlink()
    list(skills(tmp_path, source, check=False))
    assert not any(path.is_symlink() for path in stale)
    assert other.is_symlink()
    assert (claude / "new").resolve() == source / "new"


def test_conflict_preserves_local_skill(tmp_path: Path) -> None:
    local = tmp_path / ".agents/skills/coding"
    local.mkdir(parents=True)
    assert sync(tmp_path, check=True) == 1
    assert sync(tmp_path) == 1
    assert local.is_dir()
    assert not local.is_symlink()
    assert not (tmp_path / ".claude/skills/coding").is_symlink()
