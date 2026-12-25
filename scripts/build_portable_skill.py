"""Build Markdown role cards and a standalone RoleCrew skill ZIP with Python 3.11+."""

import json
from pathlib import Path
import tomllib
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/rolecrew"
REFERENCES = SKILL / "references"
AGENTS = ROOT / "agents"
ARCHIVE = ROOT / "downloads/rolecrew-skill.zip"


def build():
    # Use the published full pack as the allowlist so local additions stay local.
    with ZipFile(ROOT / "downloads/codex-agents-full-20.zip") as full:
        paths = sorted(name for name in full.namelist() if name.endswith(".toml"))
    AGENTS.mkdir(exist_ok=True)
    entries = []
    for path in paths:
        with (ROOT / path).open("rb") as source:
            role = tomllib.load(source)
        name = role["name"]
        if Path(path).stem != name or not name.replace("_", "").isalnum():
            raise ValueError(f"Unexpected role name in {path}")
        description = role["description"].strip()
        body = role["developer_instructions"].strip()
        card = REFERENCES / f"{name}.md"
        card.write_text(f"# {name}\n\n{description}\n\n{body}\n", encoding="utf-8")
        entries.append((card, description))
        agent_name = name.replace("_", "-")
        agent = AGENTS / f"{agent_name}.md"
        yaml_description = json.dumps(description, ensure_ascii=False)
        agent.write_text(
            f"---\nname: {agent_name}\ndescription: {yaml_description}\n---\n\n{body}\n",
            encoding="utf-8",
        )
    links = "\n".join(f"- [{card.stem}]({card.name}) — {description}" for card, description in entries)
    index = REFERENCES / "roles.md"
    index.write_text("# RoleCrew 角色索引\n\n" + links + "\n", encoding="utf-8")
    files = [SKILL / "SKILL.md", index, *(card for card, _ in entries)]
    with ZipFile(ARCHIVE, "w") as archive:
        for path in sorted(files):
            entry = ZipInfo(path.relative_to(SKILL.parent).as_posix())
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, path.read_bytes(), compress_type=ZIP_DEFLATED)


if __name__ == "__main__":
    build()
