"""Build the portable Rocketbot skill bundle with the Python standard library."""

import argparse
import hashlib
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "manifest.json"
VERSION = "1.0.0"


def update_manifest():
    sources = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))
    source_entries = {entry["name"]: entry for entry in sources["skills"]}
    expected = set(source_entries)
    if len(expected) != len(sources["skills"]):
        raise ValueError("Duplicate skill names in sources.json")
    actual = {path.name for path in (ROOT / "skills").iterdir() if path.is_dir()}
    if expected != actual:
        raise ValueError("Skill directories differ from sources.json")
    entries = []
    for name in sorted(expected):
        folder = ROOT / "skills" / name
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
            raise ValueError("Invalid skill name: " + name)
        files = []
        source_files = []
        for path in sorted(folder.rglob("*"), key=lambda item: item.relative_to(folder).as_posix()):
            if path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction()):
                raise ValueError("Linked paths are not distributable: " + str(path))
            if path.is_file():
                content = path.read_bytes()
                if path.suffix.lower() in {".md", ".yaml", ".yml", ".json", ".txt"}:
                    normalized = content.replace(b"\r\n", b"\n")
                    if content != normalized:
                        path.write_bytes(normalized)
                        change = {"kind": "line-endings", "path": path.relative_to(folder).as_posix(),
                                  "replacement": "LF", "reason": "Stable hashes across Git checkouts"}
                        changes = source_entries[name].setdefault("portable_changes", [])
                        if change not in changes:
                            changes.append(change)
                        content = normalized
                digest = hashlib.sha256(content).hexdigest()
                files.append({"path": path.relative_to(folder).as_posix(),
                              "sha256": digest})
                source_files.append({"path": path.relative_to(ROOT).as_posix(),
                                     "sha256": digest, "size_bytes": len(content)})
        if not any(entry["path"] == "SKILL.md" for entry in files):
            raise ValueError("Missing SKILL.md: " + name)
        entries.append({"name": name, "files": files})
        source_entries[name]["files"] = source_files
    data = {"schema_version": 1, "version": VERSION, "skills": entries}
    MANIFEST.write_bytes((json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    sources["skill_count"] = len(entries)
    sources["file_count"] = sum(len(entry["files"]) for entry in entries)
    (ROOT / "sources.json").write_bytes((json.dumps(sources, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    print("Updated manifest for {} skills".format(len(entries)))


def build():
    subprocess.run([sys.executable, str(ROOT / "scripts" / "install.py"), "--check"], check=True)
    included = [ROOT / name for name in (
        "README.md", "CATALOG.md", "ATTRIBUTION.md", "manifest.json", "sources.json")]
    for folder, suffixes in (("skills", None), ("scripts", {".py"}), ("tests", {".py"})):
        for path in sorted((ROOT / folder).rglob("*"), key=lambda item: item.relative_to(ROOT).as_posix()):
            if path.is_file() and "__pycache__" not in path.parts:
                if suffixes is None or path.suffix in suffixes:
                    included.append(path)
    for path in included:
        if not path.is_file() or path.is_symlink():
            raise ValueError("Missing or linked package file: " + str(path))
    out = ROOT / "dist"
    out.mkdir(exist_ok=True)
    target = out / ("rocketbot-skills-" + VERSION + ".zip")
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(included, key=lambda item: item.relative_to(ROOT).as_posix()):
            member = "rocketbot-skills/" + path.relative_to(ROOT).as_posix()
            info = zipfile.ZipInfo(member, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    target.with_suffix(".zip.sha256").write_bytes((digest + "  " + target.name + "\n").encode("utf-8"))
    print(str(target))
    print("SHA-256 " + digest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--update-manifest", action="store_true",
                        help="Normalize text to LF and refresh both file inventories after editing skills; do not build a ZIP")
    args = parser.parse_args()
    if args.update_manifest:
        update_manifest()
    else:
        build()


if __name__ == "__main__":
    main()
