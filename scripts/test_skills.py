import re
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = sorted(path for path in (ROOT / "skills").iterdir() if path.is_dir())
MARKDOWN = sorted(
    path.relative_to(ROOT).as_posix()
    for path in ROOT.rglob("*.md")
    if not any(part.startswith(".") for part in path.relative_to(ROOT).parts)
)


@pytest.mark.parametrize("directory", SKILLS, ids=lambda path: path.name)
def test_skill_frontmatter(directory: Path) -> None:
    text = (directory / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL)
    assert match, "Missing YAML frontmatter"
    fields = yaml.safe_load(match[1])
    assert isinstance(fields, dict)
    assert fields.get("name") == directory.name
    description = fields.get("description")
    assert isinstance(description, str)
    assert description.strip()


@pytest.mark.parametrize("filename", MARKDOWN)
def test_relative_links(filename: str) -> None:
    path = ROOT / filename
    text = path.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)\s#]+)(?:#[^)]*)?\)", text):
        if not re.match(r"[a-z]+:", target, re.IGNORECASE):
            assert (path.parent / target).exists(), f"Broken link: {target}"
