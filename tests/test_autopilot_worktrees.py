from __future__ import annotations

import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest import mock

import automation.worktrees as worktrees
from automation.worktrees import WorktreeError, ensure_fresh_research_root, ensure_safe_delta, fetch_and_verify, stage_and_validate


def git(root: Path, *arguments: str) -> str:
    return subprocess.run(["git", *arguments], cwd=root, check=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.strip()


class WorktreeSafetyTests(unittest.TestCase):
    def repository(self) -> tuple[tempfile.TemporaryDirectory[str], Path, str]:
        temporary = tempfile.TemporaryDirectory()
        root = Path(temporary.name)
        git(root, "init", "--initial-branch=main")
        git(root, "config", "user.name", "fixture")
        git(root, "config", "user.email", "fixture@example.invalid")
        (root / "README.md").write_text("base\n", encoding="utf-8")
        git(root, "add", "README.md"); git(root, "commit", "-m", "base")
        return temporary, root, git(root, "rev-parse", "HEAD")

    def test_validation_side_effect_outside_allowlist_fails_before_commit(self):
        temporary, root, _ = self.repository()
        with temporary:
            allowed = root / "automation" / "ok.py"; allowed.parent.mkdir(); allowed.write_text("ok\n", encoding="utf-8")
            (root / "control").mkdir(); (root / "control" / "forbidden.json").write_text("{}", encoding="utf-8")
            with self.assertRaisesRegex(WorktreeError, "allowlist"):
                stage_and_validate(root, lambda path: path.startswith("automation/"))

    def test_staged_credential_and_symlink_are_rejected(self):
        temporary, root, _ = self.repository()
        with temporary:
            destination = root / "automation"; destination.mkdir()
            (destination / "secret.txt").write_text("token=ghp_abcdefghijklmnopqrstuvwxyz123456\n", encoding="utf-8")
            with self.assertRaisesRegex(WorktreeError, "credential"):
                stage_and_validate(root, lambda path: path.startswith("automation/"))
            git(root, "reset")
            (destination / "secret.txt").unlink()
            if os.name != "nt":
                os.symlink("../README.md", destination / "link")
                with self.assertRaisesRegex(WorktreeError, "symlinks"):
                    stage_and_validate(root, lambda path: path.startswith("automation/"))
            else:
                link = subprocess.run(
                    ["git", "hash-object", "-w", "--stdin"], cwd=root,
                    input=b"../README.md", stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                    check=True,
                ).stdout.decode("ascii").strip()
                git(root, "update-index", "--add", "--cacheinfo", "120000,{},automation/link".format(link))
                self.assertEqual(git(root, "diff", "--cached", "--name-only"), "automation/link")
                original_run = worktrees._run
                def retain_staged_link(repository, *arguments, **kwargs):
                    if arguments == ("add", "--all"):
                        return ""
                    return original_run(repository, *arguments, **kwargs)
                with mock.patch("automation.worktrees._run", side_effect=retain_staged_link):
                    with self.assertRaisesRegex(WorktreeError, "symlinks"):
                        stage_and_validate(root, lambda path: path.startswith("automation/"))

    def test_complete_delta_and_fresh_research_root(self):
        temporary, root, base = self.repository()
        with temporary:
            destination = root / "research" / "MATH-001"; destination.mkdir(parents=True)
            (destination / "RESULT.md").write_text("checkpoint\n", encoding="utf-8")
            stage_and_validate(root, lambda path: path.startswith("research/MATH-001/"))
            git(root, "commit", "-m", "result")
            head = git(root, "rev-parse", "HEAD")
            self.assertEqual(ensure_safe_delta(root, base, head, lambda path: path.startswith("research/MATH-001/")), ["research/MATH-001/RESULT.md"])
            with self.assertRaisesRegex(WorktreeError, "already exists"):
                ensure_fresh_research_root(root, head, "research/MATH-001")

    def test_recovered_head_must_descend_from_exact_authorized_start(self):
        temporary, root, base = self.repository()
        with temporary:
            destination = root / "automation"
            destination.mkdir()
            (destination / "one.py").write_text("one\n", encoding="utf-8")
            git(root, "add", ".")
            git(root, "commit", "-m", "first sibling")
            first = git(root, "rev-parse", "HEAD")
            git(root, "checkout", "-b", "sibling", base)
            destination.mkdir()
            (destination / "two.py").write_text("two\n", encoding="utf-8")
            git(root, "add", ".")
            git(root, "commit", "-m", "second sibling")
            second = git(root, "rev-parse", "HEAD")
            with self.assertRaisesRegex(WorktreeError, "not descended"):
                ensure_safe_delta(root, first, second, lambda path: path.startswith("automation/"))

    def test_noncanonical_origin_is_rejected_before_fetch(self):
        temporary, root, _ = self.repository()
        with temporary:
            git(root, "remote", "add", "origin", "/tmp/not-github")
            with self.assertRaisesRegex(WorktreeError, "origin URL"):
                fetch_and_verify(root, "ddd99-debug/single-far-field-root")


if __name__ == "__main__":
    unittest.main()
