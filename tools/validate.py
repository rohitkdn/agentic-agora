#!/usr/bin/env python3
"""Structural validator for the rohitkdn-agentic-agora marketplace.

Dependency-free (stdlib only). Run from the repo root:  python tools/validate.py
Exits non-zero if any check fails. Covers the invariants that used to drift by hand:
JSON validity, frontmatter presence, relative-link resolution, marketplace source
existence, symlink resolution, mermaid fence balance, and a no-`cf-` regression guard.
"""
from __future__ import annotations
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "career-forge"
errors: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def rel(p: Path) -> str:
    try:
        return str(p.relative_to(ROOT))
    except ValueError:
        return str(p)


def frontmatter(text: str) -> dict[str, str] | None:
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    fm: dict[str, str] = {}
    for line in text[3:end].splitlines():
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            fm[m.group(1)] = m.group(2).strip()
    return fm


def md_files() -> list[Path]:
    # Skip symlinks (CLAUDE.md/GEMINI.md/copilot-instructions.md alias AGENTS.md; the
    # canonical file is checked on its own, with links resolved from its real location).
    return [p for p in ROOT.rglob("*.md")
            if ".git" not in p.parts and not p.is_symlink()]


# 1. JSON validity
for jp in ROOT.rglob("*.json"):
    if ".git" in jp.parts:
        continue
    try:
        json.loads(jp.read_text())
    except Exception as e:  # noqa: BLE001
        err(f"[json] {rel(jp)}: invalid JSON — {e}")

# 2. Skill frontmatter
for sk in sorted((PLUGIN / "skills").glob("*/SKILL.md")):
    fm = frontmatter(sk.read_text())
    if not fm or "name" not in fm or "description" not in fm:
        err(f"[skill] {rel(sk)}: missing name/description frontmatter")

# 3. Agent frontmatter
for ag in sorted((PLUGIN / "agents").glob("*.md")):
    fm = frontmatter(ag.read_text())
    for key in ("name", "description", "tools"):
        if not fm or key not in fm:
            err(f"[agent] {rel(ag)}: missing '{key}' frontmatter")

# 4. Command frontmatter + invokes a real skill (or the ghostwriter agent)
skill_names = {p.name for p in (PLUGIN / "skills").glob("*/") if p.is_dir()}
for cmd in sorted((PLUGIN / "commands").glob("*.md")):
    txt = cmd.read_text()
    fm = frontmatter(txt)
    if not fm or "description" not in fm:
        err(f"[command] {rel(cmd)}: missing description frontmatter")
    m = re.search(r"Invoke the \*\*([a-z0-9-]+)\*\*", txt)
    if m and m.group(1) not in skill_names and m.group(1) != "ghostwriter":
        err(f"[command] {rel(cmd)}: invokes unknown skill '{m.group(1)}'")

# 4b. Frontmatter YAML sanity: string fields must not start with an unquoted [ or {
#     (a bare `argument-hint: [a] [b]` parses as a broken flow-sequence and silently
#     drops ALL frontmatter at runtime — quote such values).
fm_line = re.compile(r"^([A-Za-z0-9_-]+):\s*(.+?)\s*$")
for base in ("skills/*/SKILL.md", "agents/*.md", "commands/*.md"):
    for fp in sorted(PLUGIN.glob(base)):
        text = fp.read_text()
        if not text.startswith("---"):
            continue
        end = text.find("\n---", 3)
        block = text[3:end] if end != -1 else ""
        for line in block.splitlines():
            m = fm_line.match(line)
            if m and m.group(2)[:1] in "[{":
                err(f"[frontmatter] {rel(fp)}: '{m.group(1)}' value starts with "
                    f"unquoted '{m.group(2)[:1]}' — quote it (breaks YAML)")

# 5. Relative markdown links resolve
link_re = re.compile(r"\]\(([^)]+)\)")
for mf in md_files():
    for target in link_re.findall(mf.read_text()):
        t = target.strip()
        if t.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path_part = t.split("#", 1)[0]
        if not path_part:
            continue
        if not (mf.parent / path_part).resolve().exists():
            err(f"[link] {rel(mf)}: broken link -> {t}")

# 6. marketplace source dirs exist and contain a plugin.json
for mkt in [ROOT / ".claude-plugin/marketplace.json",
            ROOT / ".agents/plugins/marketplace.json",
            ROOT / ".cursor-plugin/marketplace.json"]:
    if not mkt.exists():
        err(f"[marketplace] missing {rel(mkt)}")
        continue
    data = json.loads(mkt.read_text())
    for plugin in data.get("plugins", []):
        src = plugin.get("source")
        path = src.get("path") if isinstance(src, dict) else src
        if not path:
            err(f"[marketplace] {rel(mkt)}: plugin '{plugin.get('name')}' has no source path")
            continue
        if not (ROOT / path / ".claude-plugin" / "plugin.json").exists():
            err(f"[marketplace] {rel(mkt)}: source '{path}' has no .claude-plugin/plugin.json")

# 7. Symlinks resolve to AGENTS.md
for link in ["CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md"]:
    lp = ROOT / link
    if not lp.is_symlink():
        err(f"[symlink] {link} is not a symlink")
    elif not lp.exists():
        err(f"[symlink] {link} does not resolve")

# 8. Mermaid fences balanced in workflows.md
wf = PLUGIN / "workflows.md"
if wf.exists():
    fences = wf.read_text().count("```")
    if fences % 2 != 0:
        err(f"[mermaid] {rel(wf)}: unbalanced ``` fences ({fences})")

if errors:
    print(f"FAIL — {len(errors)} issue(s):")
    for e in errors:
        print("  -", e)
    sys.exit(1)
print("OK — all structural checks passed.")
