"""Exercise the real package after building and moving its distribution archive."""

import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile


class DistributionTests(unittest.TestCase):
    def test_manifest_update_normalizes_text_and_refreshes_provenance_hashes(self):
        source = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as directory:
            package = Path(directory).resolve()
            (package / "scripts").mkdir()
            shutil.copy2(source / "scripts" / "build.py", package / "scripts" / "build.py")
            skill = package / "skills" / "rocketbot-example"
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_bytes(b"---\r\nname: rocketbot-example\r\ndescription: Example\r\n---\r\nBody\r\n")
            provenance = {"skills": [{"name": "rocketbot-example", "source": {"path": "original.md"},
                                       "attribution": {"author": "Example Author"}, "files": []}]}
            (package / "sources.json").write_text(json.dumps(provenance), encoding="utf-8")
            subprocess.run([sys.executable, str(package / "scripts" / "build.py"), "--update-manifest"],
                           capture_output=True, check=True)
            content = (skill / "SKILL.md").read_bytes()
            self.assertNotIn(b"\r", content)
            manifest = json.loads((package / "manifest.json").read_text(encoding="utf-8"))
            sources = json.loads((package / "sources.json").read_text(encoding="utf-8"))
            expected_hash = hashlib.sha256(content).hexdigest()
            self.assertEqual(expected_hash, manifest["skills"][0]["files"][0]["sha256"])
            self.assertEqual(expected_hash, sources["skills"][0]["files"][0]["sha256"])
            self.assertEqual(len(content), sources["skills"][0]["files"][0]["size_bytes"])
            self.assertEqual(provenance["skills"][0]["attribution"], sources["skills"][0]["attribution"])

    def test_zip_is_reproducible_and_installs_from_another_directory(self):
        source = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as directory:
            temporary = Path(directory).resolve()
            package = temporary / "source"
            package.mkdir()
            for name in ("skills", "scripts", "tests"):
                shutil.copytree(source / name, package / name,
                                ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            for name in ("README.md", "CATALOG.md", "ATTRIBUTION.md", "manifest.json", "sources.json"):
                shutil.copy2(source / name, package / name)

            def run(script, *args):
                return subprocess.run([sys.executable, str(script), *args], cwd=temporary,
                                      capture_output=True, text=True, encoding="utf-8", check=True)

            run(package / "scripts" / "build.py")
            archive = next((package / "dist").glob("*.zip"))
            first_digest = hashlib.sha256(archive.read_bytes()).hexdigest()
            run(package / "scripts" / "build.py")
            self.assertEqual(first_digest, hashlib.sha256(archive.read_bytes()).hexdigest())
            with zipfile.ZipFile(archive) as zipped:
                self.assertEqual(sorted(zipped.namelist()), zipped.namelist())
                zipped.extractall(temporary / "moved")
            moved = temporary / "moved" / "rocketbot-skills"
            installer = moved / "scripts" / "install.py"
            destination = temporary / "another-client-home" / "skills"
            run(installer, "--check")
            run(installer, "--dry-run", "--dest", str(destination))
            self.assertFalse(destination.exists())
            run(installer, "--dest", str(destination))
            repeated = run(installer, "--dest", str(destination))
            manifest = json.loads((moved / "manifest.json").read_text(encoding="utf-8"))
            self.assertIn("Installed 0;", repeated.stdout)
            self.assertEqual(len(manifest["skills"]), len(list(destination.iterdir())))
            for skill in manifest["skills"]:
                for item in skill["files"]:
                    installed = destination / skill["name"] / item["path"]
                    self.assertEqual(item["sha256"], hashlib.sha256(installed.read_bytes()).hexdigest())


if __name__ == "__main__":
    unittest.main()
