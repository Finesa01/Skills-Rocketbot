"""Run with: python -m unittest discover -s tests -v (Python 3.9+)."""

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "install.py"
SPEC = importlib.util.spec_from_file_location("rocketbot_skill_installer", SCRIPT)
INSTALLER = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = INSTALLER
SPEC.loader.exec_module(INSTALLER)


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.package = self.root / "portable package"
        (self.package / "scripts").mkdir(parents=True)
        shutil.copyfile(SCRIPT, self.package / "scripts" / "install.py")
        self.destination = self.root / "new home" / "skills"
        self.write_skill("rocketbot-alpha", {
            "SKILL.md": b"---\nname: rocketbot-alpha\ndescription: Test\n---\n# Alpha\n",
            "references/commands.txt": b"Auxiliary content\n",
        })
        self.write_skill("rocketbot-beta", {
            "SKILL.md": b"---\nname: rocketbot-beta\ndescription: Test\n---\n# Beta\n",
        })
        self.write_manifest()

    def write_skill(self, name, files):
        for relative, data in files.items():
            path = self.package / "skills" / name / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)

    def write_manifest(self):
        skills = []
        for directory in sorted((self.package / "skills").iterdir()):
            skills.append({"name": directory.name, "files": [
                {"path": path.relative_to(directory).as_posix(), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
                for path in sorted(directory.rglob("*")) if path.is_file()
            ]})
        self.manifest = {"schema_version": 1, "version": "1.0.0", "skills": skills}
        self.save_manifest()

    def save_manifest(self):
        (self.package / "manifest.json").write_text(json.dumps(self.manifest), encoding="utf-8")

    def run_installer(self, *arguments, destination=True, env=None):
        command = [sys.executable, "-B", str(self.package / "scripts" / "install.py")]
        if destination:
            command.extend(["--dest", str(self.destination)])
        command.extend(arguments)
        return subprocess.run(command, cwd=self.root, capture_output=True, text=True, env=env, timeout=30)

    def assert_ok(self, result):
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def assert_rejected(self, result):
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_new_install_copies_auxiliary_files_and_is_portable(self):
        moved = self.root / "moved elsewhere"
        self.package.rename(moved)
        self.package = moved
        result = self.run_installer()
        self.assert_ok(result)
        self.assertIn("Installed 2", result.stdout)
        for source in (self.package / "skills").rglob("*"):
            if source.is_file():
                target = self.destination / source.relative_to(self.package / "skills")
                self.assertEqual(target.read_bytes(), source.read_bytes())

    def test_repeat_install_skips_identical_without_rewriting(self):
        self.assert_ok(self.run_installer())
        installed = self.destination / "rocketbot-alpha" / "SKILL.md"
        original_time = installed.stat().st_mtime_ns
        result = self.run_installer()
        self.assert_ok(result)
        self.assertIn("Installed 0; identical, skipped 2", result.stdout)
        self.assertEqual(installed.stat().st_mtime_ns, original_time)

    def test_conflict_aborts_whole_collection_before_writing(self):
        conflicting = self.destination / "rocketbot-beta" / "SKILL.md"
        conflicting.parent.mkdir(parents=True)
        conflicting.write_text("User's existing skill", encoding="utf-8")
        untouched = self.destination / "unrelated" / "notes.txt"
        untouched.parent.mkdir()
        untouched.write_text("Keep me", encoding="utf-8")
        result = self.run_installer()
        self.assert_rejected(result)
        self.assertFalse((self.destination / "rocketbot-alpha").exists())
        self.assertEqual(conflicting.read_text(), "User's existing skill")
        self.assertEqual(untouched.read_text(), "Keep me")

    def test_tampered_source_hash_rejected(self):
        (self.package / "skills" / "rocketbot-beta" / "SKILL.md").write_bytes(b"tampered")
        self.assert_rejected(self.run_installer())
        self.assertFalse(self.destination.exists())

    def test_unsafe_manifest_paths_rejected(self):
        original = self.manifest["skills"][0]["files"][0]["path"]
        for unsafe in ("../escape.md", "/absolute.md", "C:/escape.md", "x\\escape.md", "x/../escape.md", "x//file.md", "NUL.txt", "x/file.md:stream"):
            with self.subTest(path=unsafe):
                self.manifest["skills"][0]["files"][0]["path"] = unsafe
                self.save_manifest()
                self.assert_rejected(self.run_installer())
                self.assertFalse(self.destination.exists())
        self.manifest["skills"][0]["files"][0]["path"] = original

    def test_unlisted_file_and_directory_rejected(self):
        unexpected = self.package / "skills" / "rocketbot-alpha" / "extra.txt"
        unexpected.write_text("unlisted", encoding="utf-8")
        self.assert_rejected(self.run_installer("--check"))
        unexpected.unlink()
        unexpected.mkdir()
        self.assert_rejected(self.run_installer("--check"))
        self.assertFalse(self.destination.exists())

    def test_missing_skill_and_extra_skill_rejected(self):
        missing = self.package / "skills" / "rocketbot-beta"
        moved = self.root / "held-skill"
        missing.rename(moved)
        self.assert_rejected(self.run_installer("--check"))
        moved.rename(missing)
        (self.package / "skills" / "unlisted-skill").mkdir()
        self.assert_rejected(self.run_installer("--check"))

    def test_dry_run_does_not_create_directories_and_checks_conflicts(self):
        result = self.run_installer("--dry-run")
        self.assert_ok(result)
        self.assertIn("would install 2", result.stdout)
        self.assertFalse(self.destination.parent.exists())
        conflict = self.destination / "rocketbot-beta"
        conflict.mkdir(parents=True)
        self.assert_rejected(self.run_installer("--dry-run"))
        self.assertFalse((self.destination / "rocketbot-alpha").exists())

    def test_check_ignores_destination(self):
        self.destination.parent.mkdir(parents=True)
        self.destination.write_text("not a directory", encoding="utf-8")
        self.assert_ok(self.run_installer("--check"))
        self.assertEqual(self.destination.read_text(), "not a directory")

    def test_codex_home_default(self):
        environment = dict(os.environ, CODEX_HOME=str(self.root / "custom codex"))
        result = self.run_installer(destination=False, env=environment)
        self.assert_ok(result)
        self.assertTrue((self.root / "custom codex" / "skills" / "rocketbot-alpha" / "SKILL.md").is_file())
        self.assertFalse(self.destination.exists())

    def test_failure_rolls_back_only_new_content(self):
        existing = self.destination / "rocketbot-beta"
        existing.parent.mkdir(parents=True)
        shutil.copytree(self.package / "skills" / "rocketbot-beta", existing)
        existing_before = (existing / "SKILL.md").read_bytes()
        unrelated = self.destination / "private.txt"
        unrelated.write_bytes(b"keep unrelated")
        package = INSTALLER.validate_package(self.package)
        pending, identical = INSTALLER.plan_install(package, self.destination)
        self.assertEqual([skill.name for skill in identical], ["rocketbot-beta"])
        real_copy = INSTALLER.Changes.copy_file

        def copy_then_fail(changes, source, target, checksum):
            real_copy(changes, source, target, checksum)
            raise OSError("simulated write failure")

        with mock.patch.object(INSTALLER.Changes, "copy_file", copy_then_fail):
            with self.assertRaises(INSTALLER.InstallError):
                INSTALLER.install(package, self.destination, pending)
        self.assertFalse((self.destination / "rocketbot-alpha").exists())
        self.assertEqual((existing / "SKILL.md").read_bytes(), existing_before)
        self.assertEqual(unrelated.read_bytes(), b"keep unrelated")

    def test_destination_created_after_preflight_is_not_overwritten(self):
        package = INSTALLER.validate_package(self.package)
        pending, _ = INSTALLER.plan_install(package, self.destination)
        conflict = self.destination / "rocketbot-beta"
        conflict.mkdir(parents=True)
        (conflict / "user.txt").write_bytes(b"concurrent content")
        with self.assertRaises(INSTALLER.InstallError):
            INSTALLER.install(package, self.destination, pending)
        self.assertFalse((self.destination / "rocketbot-alpha").exists())
        self.assertEqual((conflict / "user.txt").read_bytes(), b"concurrent content")

    def test_source_symlink_rejected(self):
        link = self.package / "skills" / "rocketbot-alpha" / "external.txt"
        try:
            link.symlink_to(self.root / "outside.txt")
        except OSError as exc:
            self.skipTest("Symbolic links unavailable: {}".format(exc))
        self.assert_rejected(self.run_installer("--check"))
        self.assertFalse(self.destination.exists())

    def test_destination_ancestor_symlink_rejected(self):
        outside = self.root / "outside"
        outside.mkdir()
        self.destination.parent.parent.mkdir(parents=True, exist_ok=True)
        try:
            self.destination.parent.symlink_to(outside, target_is_directory=True)
        except OSError as exc:
            self.skipTest("Symbolic links unavailable: {}".format(exc))
        self.assert_rejected(self.run_installer())
        self.assertEqual(list(outside.iterdir()), [])

    @unittest.skipUnless(sys.platform == "win32", "Windows junction test")
    def test_windows_junctions_rejected_in_package_and_destination(self):
        import _winapi
        create_junction = getattr(_winapi, "CreateJunction", None)
        if create_junction is None:
            self.skipTest("This Python does not expose CreateJunction")
        outside = self.root / "junction target"
        outside.mkdir()
        (outside / "untouched.txt").write_bytes(b"outside content")
        links = [
            self.package / "skills" / "rocketbot-alpha" / "linked-directory",
            self.destination.parent,
        ]
        for link in links:
            with self.subTest(path=link.name):
                create_junction(str(outside), str(link))
                try:
                    result = self.run_installer()
                    self.assert_rejected(result)
                    self.assertIn("reparse points", result.stderr)
                finally:
                    os.rmdir(link)  # Remove only the junction, not its target.
                self.assertEqual((outside / "untouched.txt").read_bytes(), b"outside content")
                self.assertEqual(len(list(outside.iterdir())), 1)


if __name__ == "__main__":
    unittest.main()
