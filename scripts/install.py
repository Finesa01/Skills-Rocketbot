#!/usr/bin/env python3
"""Validate and install this portable skill collection, without replacing skills.

Python 3.9+; only the standard library is required. All package paths are
relative to this script's parent directory, regardless of the working directory.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys
from dataclasses import dataclass
from typing import Dict, List, Set, Tuple


class InstallError(Exception):
    """A package or destination cannot be installed safely."""


@dataclass(frozen=True)
class Skill:
    name: str
    files: Dict[str, str]
    directories: Set[str]


@dataclass(frozen=True)
class Package:
    root: Path
    version: str
    skills: Tuple[Skill, ...]


def is_link(info: os.stat_result) -> bool:
    # Windows junctions and other reparse points are not always is_symlink().
    return stat.S_ISLNK(info.st_mode) or bool(
        getattr(info, "st_file_attributes", 0) & 0x400
    )


def checked_stat(path: Path):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return None
    if is_link(info):
        raise InstallError("Links and reparse points are not allowed: {}".format(path))
    return info


def check_directory_chain(path: Path) -> None:
    for part in reversed((path,) + tuple(path.parents)):
        info = checked_stat(part)
        if info is not None and not stat.S_ISDIR(info.st_mode):
            raise InstallError("Expected a directory: {}".format(part))


def regular_file(path: Path):
    info = checked_stat(path)
    if info is None or not stat.S_ISREG(info.st_mode):
        raise InstallError("Expected a regular file: {}".format(path))
    return info


def open_source(path: Path):
    regular_file(path)
    flags = os.O_RDONLY | getattr(os, "O_BINARY", 0) | getattr(os, "O_NOFOLLOW", 0)
    descriptor = os.open(str(path), flags)
    try:
        if not stat.S_ISREG(os.fstat(descriptor).st_mode):
            raise InstallError("Expected a regular file: {}".format(path))
        return os.fdopen(descriptor, "rb")
    except BaseException:
        os.close(descriptor)
        raise


def digest_file(path: Path) -> str:
    digest = hashlib.sha256()
    with open_source(path) as stream:
        for chunk in iter(lambda: stream.read(128 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def safe_relative_path(value: str) -> str:
    if not isinstance(value, str) or not value or "\\" in value:
        raise InstallError("Invalid manifest file path: {!r}".format(value))
    for part in value.split("/"):
        if (
            not part
            or part in (".", "..")
            or part.endswith((".", " "))
            or re.search(r'[\x00-\x1f<>:"|?*]', part)
            or re.fullmatch(r"(?i:con|prn|aux|nul|com[1-9]|lpt[1-9])", part.split(".")[0])
        ):
            raise InstallError("Unsafe manifest file path: {!r}".format(value))
    return value


def unique_json_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise InstallError("Duplicate JSON key: {!r}".format(key))
        result[key] = value
    return result


def inspect_tree(root: Path) -> Tuple[Dict[str, str], Set[str]]:
    check_directory_chain(root)
    if checked_stat(root) is None:
        raise InstallError("Missing skill directory: {}".format(root))
    files = {}
    directories = set()
    pending = [root]
    while pending:
        directory = pending.pop()
        check_directory_chain(directory)
        with os.scandir(directory) as entries:
            for entry in entries:
                path = Path(entry.path)
                info = checked_stat(path)
                relative = path.relative_to(root).as_posix()
                safe_relative_path(relative)
                if info is None:
                    raise InstallError("File disappeared during validation: {}".format(path))
                if stat.S_ISDIR(info.st_mode):
                    directories.add(relative)
                    pending.append(path)
                elif stat.S_ISREG(info.st_mode):
                    files[relative] = digest_file(path)
                else:
                    raise InstallError("Unsupported filesystem object: {}".format(path))
    return files, directories


def validate_package(root: Path) -> Package:
    root = Path(os.path.abspath(str(root)))
    check_directory_chain(root)
    manifest_path = root / "manifest.json"
    with open_source(manifest_path) as stream:
        try:
            manifest = json.load(stream, object_pairs_hook=unique_json_object)
        except (ValueError, UnicodeError) as exc:
            raise InstallError("Invalid manifest JSON: {}".format(exc)) from exc
    if not isinstance(manifest, dict) or type(manifest.get("schema_version")) is not int or manifest["schema_version"] != 1:
        raise InstallError("manifest.json must use schema_version 1.")
    version = manifest.get("version")
    if not isinstance(version, str) or not version.strip():
        raise InstallError("The manifest needs a nonempty version string.")
    entries = manifest.get("skills")
    if not isinstance(entries, list) or not entries:
        raise InstallError("The manifest needs a nonempty skills list.")
    skills = []
    names = set()
    for entry in entries:
        if not isinstance(entry, dict):
            raise InstallError("Each manifest skill must be an object.")
        name = entry.get("name")
        if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
            raise InstallError("Invalid skill name: {!r}".format(name))
        safe_relative_path(name)
        if name in names:
            raise InstallError("Duplicate skill name: {}".format(name))
        names.add(name)
        listed_files = entry.get("files")
        if not isinstance(listed_files, list) or not listed_files:
            raise InstallError("Skill {} needs a nonempty files list.".format(name))
        files = {}
        directories = set()
        for item in listed_files:
            if not isinstance(item, dict):
                raise InstallError("File entries must be objects for {}.".format(name))
            relative = safe_relative_path(item.get("path"))
            checksum = item.get("sha256")
            if not isinstance(checksum, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", checksum):
                raise InstallError("Invalid SHA-256 for {}/{}.".format(name, relative))
            if relative in files:
                raise InstallError("Duplicate manifest path: {}/{}".format(name, relative))
            files[relative] = checksum.lower()
            parts = relative.split("/")
            directories.update("/".join(parts[:i]) for i in range(1, len(parts)))
        if "SKILL.md" not in files:
            raise InstallError("Skill {} is missing SKILL.md in the manifest.".format(name))
        all_paths = list(files) + list(directories)
        if len({path.casefold() for path in all_paths}) != len(all_paths):
            raise InstallError("Conflicting or case-ambiguous paths in {}.".format(name))
        skills.append(Skill(name, files, directories))

    skills_root = root / "skills"
    check_directory_chain(skills_root)
    if checked_stat(skills_root) is None:
        raise InstallError("Missing skills directory: {}".format(skills_root))
    actual_names = set()
    with os.scandir(skills_root) as children:
        for child in children:
            info = checked_stat(Path(child.path))
            if info is None or not stat.S_ISDIR(info.st_mode):
                raise InstallError("Only skill directories are allowed in skills/: {}".format(child.name))
            actual_names.add(child.name)
    if actual_names != names:
        raise InstallError("Skill inventory differs from manifest (missing: {}; extra: {}).".format(
            ", ".join(sorted(names - actual_names)) or "none",
            ", ".join(sorted(actual_names - names)) or "none",
        ))
    for skill in skills:
        actual_files, actual_directories = inspect_tree(skills_root / skill.name)
        if actual_files != skill.files or actual_directories != skill.directories:
            raise InstallError("Inventory or SHA-256 mismatch in skill: {}".format(skill.name))
    return Package(root, version, tuple(skills))


def plan_install(package: Package, destination: Path) -> Tuple[List[Skill], List[Skill]]:
    check_directory_chain(destination)
    existing_names = {}
    if checked_stat(destination) is not None:
        with os.scandir(destination) as children:
            for child in children:
                existing_names.setdefault(child.name.casefold(), []).append(child.name)
    pending = []
    identical = []
    conflicts = []
    for skill in package.skills:
        names = existing_names.get(skill.name.casefold(), [])
        if names and names != [skill.name]:
            conflicts.append(skill.name + " (case-ambiguous destination name)")
            continue
        target = destination / skill.name
        info = checked_stat(target)
        if info is None:
            pending.append(skill)
        elif not stat.S_ISDIR(info.st_mode):
            conflicts.append(skill.name + " (not a directory)")
        else:
            files, directories = inspect_tree(target)
            if files == skill.files and directories == skill.directories:
                identical.append(skill)
            else:
                conflicts.append(skill.name)
    if conflicts:
        raise InstallError("Existing skills differ; no files were written: {}".format(
            ", ".join(conflicts)
        ))
    return pending, identical


def identity(info: os.stat_result) -> Tuple[int, int]:
    return info.st_dev, info.st_ino


class Changes:
    """Record our own creations so rollback never removes pre-existing content."""

    def __init__(self):
        self.created = []

    def make_directory(self, path: Path) -> None:
        check_directory_chain(path.parent)
        path.mkdir()  # Exclusive: a path created by someone else is never reused.
        self.created.append((path, True, identity(path.lstat())))

    def ensure_parents(self, path: Path) -> None:
        missing = []
        current = path
        while checked_stat(current) is None:
            missing.append(current)
            current = current.parent
        check_directory_chain(current)
        for directory in reversed(missing):
            self.make_directory(directory)

    def copy_file(self, source: Path, target: Path, checksum: str) -> None:
        check_directory_chain(source.parent)
        check_directory_chain(target.parent)
        digest = hashlib.sha256()
        with open_source(source) as original:
            with target.open("xb") as output:
                self.created.append((target, False, identity(os.fstat(output.fileno()))))
                for chunk in iter(lambda: original.read(128 * 1024), b""):
                    digest.update(chunk)
                    output.write(chunk)
        if digest.hexdigest() != checksum:
            raise InstallError("Source changed during installation: {}".format(source))

    def rollback(self) -> List[str]:
        errors = []
        for path, directory, original_identity in reversed(self.created):
            try:
                check_directory_chain(path.parent)
                info = checked_stat(path)
                if info is None:
                    continue
                if identity(info) != original_identity:
                    raise InstallError("Path changed; left untouched: {}".format(path))
                if directory:
                    path.rmdir()  # Only empty directories, never recursive deletion.
                else:
                    path.unlink()
            except (OSError, InstallError) as exc:
                errors.append(str(exc))
        return errors


def install(package: Package, destination: Path, pending: List[Skill]) -> None:
    if not pending:
        return
    changes = Changes()
    try:
        changes.ensure_parents(destination)
        for skill in pending:
            target = destination / skill.name
            changes.make_directory(target)
            for relative in sorted(skill.directories, key=lambda item: (item.count("/"), item)):
                changes.make_directory(target / relative)
            for relative, checksum in sorted(skill.files.items()):
                changes.copy_file(package.root / "skills" / skill.name / relative, target / relative, checksum)
    except BaseException as exc:
        rollback_errors = changes.rollback()
        if rollback_errors:
            raise InstallError("Installation failed: {}. Rollback needs attention: {}".format(
                exc, "; ".join(rollback_errors)
            )) from exc
        if isinstance(exc, (KeyboardInterrupt, SystemExit)):
            raise
        raise InstallError("Installation failed; newly created files were removed: {}".format(exc)) from exc


def default_destination() -> Path:
    codex_home = os.environ.get("CODEX_HOME")
    return (Path(codex_home).expanduser() if codex_home else Path.home() / ".codex") / "skills"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--check", action="store_true", help="Validate the package only; do not inspect or change the destination.")
    modes.add_argument("--dry-run", action="store_true", help="Validate the package and all destination conflicts without writing.")
    parser.add_argument("--dest", type=Path, default=default_destination(), help="Skills directory (default: CODEX_HOME/skills or ~/.codex/skills).")
    args = parser.parse_args(argv)
    try:
        package = validate_package(Path(__file__).absolute().parent.parent)
        print("Validated package {}: {} skills.".format(package.version, len(package.skills)))
        if args.check:
            return 0
        destination = Path(os.path.abspath(str(args.dest.expanduser())))
        pending, identical = plan_install(package, destination)
        if args.dry_run:
            print("Dry run: would install {}; identical {}; destination: {}".format(
                len(pending), len(identical), destination
            ))
        else:
            install(package, destination, pending)
            print("Installed {}; identical, skipped {}; destination: {}".format(
                len(pending), len(identical), destination
            ))
        return 0
    except (InstallError, OSError) as exc:
        print("ERROR: {}".format(exc), file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("ERROR: Installation interrupted; rollback completed.", file=sys.stderr)
        return 130


if __name__ == "__main__":
    sys.exit(main())
