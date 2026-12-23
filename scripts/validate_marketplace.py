#!/usr/bin/env python3
"""Offline structural checks for the nicu-ai-tools Claude Code marketplace."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_skill_file(path: Path) -> None:
    if not path.is_file():
        fail(f"Missing SKILL.md: {path.relative_to(ROOT)}")
    content = path.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        fail(f"Missing YAML frontmatter: {path.relative_to(ROOT)}")
    end = content.find("\n---", 4)
    if end < 0:
        fail(f"Unclosed YAML frontmatter: {path.relative_to(ROOT)}")
    frontmatter = content[4:end]
    if not re.search(r"(?m)^name:\s*\S", frontmatter):
        fail(f"Missing frontmatter name: {path.relative_to(ROOT)}")
    if not re.search(r"(?m)^description:\s*\S", frontmatter):
        fail(f"Missing frontmatter description: {path.relative_to(ROOT)}")


def main() -> None:
    if not MARKETPLACE.is_file():
        fail("Missing .claude-plugin/marketplace.json")
    try:
        data = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"Invalid marketplace JSON: {exc}")

    if not isinstance(data.get("name"), str) or not SLUG.fullmatch(data["name"]):
        fail("Marketplace name must be a lowercase kebab-case slug")
    if not isinstance(data.get("owner"), dict) or not data["owner"].get("name"):
        fail("Marketplace owner.name is required")
    plugins = data.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        fail("Marketplace plugins must be a non-empty array")

    seen: set[str] = set()
    for index, plugin in enumerate(plugins):
        label = f"plugins[{index}]"
        name = plugin.get("name") if isinstance(plugin, dict) else None
        if not isinstance(name, str) or not SLUG.fullmatch(name):
            fail(f"{label}.name must be a lowercase kebab-case slug")
        if name in seen:
            fail(f"Duplicate plugin name: {name}")
        seen.add(name)

        source = plugin.get("source")
        if isinstance(source, str):
            if not source.startswith("./"):
                fail(f"{label}.source must be a relative path or a source object")
            plugin_dir = (ROOT / source[2:]).resolve()
            if ROOT not in plugin_dir.parents:
                fail(f"{label}.source escapes the repository")
            manifest = plugin_dir / ".claude-plugin" / "plugin.json"
            if not manifest.is_file():
                fail(f"{label} local plugin is missing {manifest.relative_to(ROOT)}")
            try:
                manifest_data = json.loads(manifest.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                fail(f"Invalid {manifest.relative_to(ROOT)}: {exc}")
            if manifest_data.get("name") != name:
                fail(f"{manifest.relative_to(ROOT)} name does not match marketplace entry")
            for key in ("skills", "commands", "agents"):
                paths = manifest_data.get(key)
                if paths is None:
                    continue
                if isinstance(paths, str):
                    paths = [paths]
                if not isinstance(paths, list):
                    fail(f"{manifest.relative_to(ROOT)} {key} must be a string or array")
                for relative in paths:
                    if not isinstance(relative, str) or not relative.startswith("./"):
                        fail(f"{manifest.relative_to(ROOT)} has invalid {key} path: {relative!r}")
                    target = (plugin_dir / relative[2:]).resolve()
                    if plugin_dir not in target.parents and target != plugin_dir:
                        fail(f"{manifest.relative_to(ROOT)} {key} path escapes plugin directory")
                    if not target.exists():
                        fail(f"{manifest.relative_to(ROOT)} references missing {key} path: {relative}")
        elif isinstance(source, dict):
            kind = source.get("source")
            if kind == "github":
                if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", str(source.get("repo", ""))):
                    fail(f"{label} github source requires owner/repository")
            elif kind == "git-subdir":
                for key in ("url", "path", "ref"):
                    if not source.get(key):
                        fail(f"{label} git-subdir source requires {key}")
                # A git-subdir source can point either to a complete Claude plugin
                # (with its own .claude-plugin/plugin.json) or to a skill-only bundle.
                # Apply the strict/skills rules only when the marketplace entry explicitly
                # declares skill paths; full plugins may instead provide hooks, MCP config,
                # commands, agents, or skills through their own plugin manifest.
                skills = plugin.get("skills")
                if skills is not None:
                    if plugin.get("strict") is not False:
                        fail(f"{label} skill bundle must set strict:false")
                    if not isinstance(skills, list) or not skills:
                        fail(f"{label} git-subdir skill bundle requires a non-empty skills array")
                    for skill in skills:
                        if not isinstance(skill, str) or not skill.startswith("./") or ".." in Path(skill).parts:
                            fail(f"{label} contains an unsafe skill path: {skill!r}")
                    if len(skills) != len(set(skills)):
                        fail(f"{label} contains duplicate skill paths")
            else:
                fail(f"{label} has unsupported source type: {kind!r}")
        else:
            fail(f"{label}.source is missing or invalid")

    # Validate all maintained top-level skills.
    for skill in sorted((ROOT / "skills").glob("*/SKILL.md")):
        check_skill_file(skill)

    # The installable core plugin must stay byte-for-byte synchronized with source skills.
    for skill_name in ("web-maintenance", "automotive-diagnostics", "electronics-engineering"):
        source = ROOT / "skills" / skill_name / "SKILL.md"
        packaged = ROOT / "plugins" / "nicu-core-skills" / "skills" / skill_name / "SKILL.md"
        check_skill_file(source)
        check_skill_file(packaged)
        if source.read_bytes() != packaged.read_bytes():
            fail(f"Packaged skill is out of sync: {skill_name}")

    # Keep copy/paste install commands synchronized with the actual marketplace.
    readme = ROOT / "README.md"
    if not readme.is_file():
        fail("Missing README.md")
    commands = re.findall(
        rf"/plugin install ([a-z0-9-]+)@{re.escape(data['name'])}",
        readme.read_text(encoding="utf-8"),
    )
    if len(commands) != len(set(commands)):
        fail("README.md contains duplicate plugin install commands")
    if set(commands) != seen:
        missing = sorted(seen - set(commands))
        stale = sorted(set(commands) - seen)
        fail(f"README install commands are out of sync (missing={missing}, stale={stale})")

    print(f"OK: marketplace JSON, {len(plugins)} unique plugin entries, README commands, local manifests, and core skills validated.")


if __name__ == "__main__":
    main()
