#!/usr/bin/env python3
"""Package skill folders, unchanged, into a plugin zip for upload to another Claude account.

Usage:
    python3 package_plugin.py <plugin-name> <out.zip> <skill-folder> [<skill-folder> ...]

Each skill folder is copied byte for byte to skills/<folder-name>/ and a
.claude-plugin/plugin.json is added. Every file is checked against its source after
zipping. Prints OK or FAIL lines; exit code 0 only when there is no FAIL.
"""

import hashlib
import json
import os
import re
import sys
import zipfile
from pathlib import Path

SKIP = {".DS_Store", "__MACOSX", "Thumbs.db"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def skill_name(skill_md):
    text = skill_md.read_text(encoding="utf-8-sig", errors="replace")
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if not m:
        return None
    for line in m.group(1).splitlines():
        if line.strip().startswith("name:"):
            return line.split(":", 1)[1].strip().strip("\"'")
    return None


def files_in(folder: Path):
    found = []
    for root, dirs, files in os.walk(folder, followlinks=True):
        dirs[:] = sorted(d for d in dirs if d not in SKIP)
        for name in sorted(files):
            if name not in SKIP:
                found.append(Path(root) / name)
    return found


def symlinks_in(folder: Path):
    return [p for p in folder.rglob("*") if p.is_symlink()]


def main(argv):
    if len(argv) < 4:
        print(__doc__)
        return 1
    plugin, out, folders = argv[1], Path(argv[2]), [Path(f) for f in argv[3:]]
    fails = []

    if not NAME_RE.match(plugin):
        fails.append(f"plugin name '{plugin}' must be lowercase letters, digits and hyphens")

    if not folders:
        fails.append("no skill folders given")
    seen, names = {}, {}
    for f in folders:
        md = f / "SKILL.md"
        if not f.is_dir():
            fails.append(f"{f}: not a folder")
            continue
        if not md.is_file():
            fails.append(f"{f}: no SKILL.md")
            continue
        name = skill_name(md)
        if not name:
            fails.append(f"{f}: SKILL.md has no name in its frontmatter")
        elif name in names:
            fails.append(f"two skills share the name '{name}': {names[name]} and {f}. Ask the user which to keep; don't rename either")
        else:
            names[name] = f
        if f.name in seen:
            fails.append(f"two skills share the folder name '{f.name}': {seen[f.name]} and {f}. Ask the user which to keep; don't rename either")
        seen[f.name] = f
        for link in symlinks_in(f):
            if not link.exists():
                fails.append(f"{link}: a broken link, so its target can't be packed")

    if fails:
        for line in fails:
            print("FAIL", line)
        return 1

    manifest = {
        "name": plugin,
        "version": "1.0.0",
        "description": f"{len(folders)} skills moved from a personal Claude account",
    }
    expected = {}
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(".claude-plugin/plugin.json", json.dumps(manifest, indent=2) + "\n")
        for f in folders:
            for p in files_in(f):
                arc = f"skills/{f.name}/{p.relative_to(f).as_posix()}"
                try:
                    data = p.read_bytes()
                except OSError as e:
                    fails.append(f"{p}: can't be read ({e.strerror})")
                    continue
                z.writestr(arc, data)
                expected[arc] = sha(data)

    if fails:
        for line in fails:
            print("FAIL", line)
        return 1

    with zipfile.ZipFile(out) as z:
        names = set(z.namelist())
        for arc, digest in expected.items():
            if arc not in names:
                fails.append(f"{arc}: missing from the zip")
            elif sha(z.read(arc)) != digest:
                fails.append(f"{arc}: differs from the original")

    if fails:
        for line in fails:
            print("FAIL", line)
        return 1
    for f in folders:
        count = sum(1 for a in expected if a.startswith(f"skills/{f.name}/"))
        print(f"OK {f.name}: {count} files, unchanged")
    print(f"OK {out} ({len(folders)} skills, {len(expected)} files)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
