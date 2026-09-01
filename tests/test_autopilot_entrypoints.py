"""Subprocess regressions for package-safe automation shell entrypoints."""
from __future__ import annotations

import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile
import textwrap
import unittest


REPOSITORY = "ddd99-debug/single-far-field-root"


class _TemporaryFixture:
    def __init__(self, temporary: tempfile.TemporaryDirectory[str], values: tuple[object, ...]):
        self.temporary = temporary
        self.values = values

    def __enter__(self) -> "_TemporaryFixture":
        return self

    def __exit__(self, exception_type, exception, traceback) -> None:
        self.temporary.cleanup()

    def __iter__(self):
        return iter(self.values)


class PackageEntrypointSubprocessTests(unittest.TestCase):
    """Exercise the published wrappers without ambient Python import state."""

    def setUp(self) -> None:
        self.source_root = Path(__file__).resolve().parents[1]
        self.real_git = shutil.which("git")
        if self.real_git is None:
            self.fail("git is required for the shell-entrypoint regression fixtures")

    @staticmethod
    def _write_executable(path: Path, content: str) -> None:
        path.write_text(textwrap.dedent(content).lstrip(), encoding="utf-8")
        path.chmod(path.stat().st_mode | stat.S_IXUSR)

    def _fixture(self) -> _TemporaryFixture:
        temporary = tempfile.TemporaryDirectory()
        root = Path(temporary.name)
        repo, bin_dir, unrelated = root / "repo", root / "bin", root / "unrelated"
        shutil.copytree(self.source_root / "automation", repo / "automation")
        # A Windows checkout may retain CRLF for the shell sources, while the
        # supported runtime is Bash on Linux.  Keep this fixture aligned with
        # the production execution environment without changing source bytes.
        for shell_source in (repo / "automation").rglob("*.sh"):
            shell_source.write_bytes(shell_source.read_bytes().replace(b"\r\n", b"\n"))
        unrelated.mkdir()
        subprocess.run([self.real_git, "init", "--initial-branch=main", str(repo)], check=True, stdout=subprocess.DEVNULL)
        subprocess.run([self.real_git, "-C", str(repo), "remote", "add", "origin", "https://github.com/{}.git".format(REPOSITORY)], check=True)
        bin_dir.mkdir()

        self._write_executable(bin_dir / "gh", """
            #!/usr/bin/env python3
            import os
            import sys

            arguments = sys.argv[1:]
            if arguments[:2] == ["api", "user"]:
                print(os.environ.get("FAKE_GH_LOGIN", "yuezidd-eng"))
            elif arguments[:2] == ["api", "repos/ddd99-debug/single-far-field-root"]:
                print("ddd99-debug/single-far-field-root")
            elif arguments[:2] in (["label", "list"], ["issue", "list"], ["pr", "list"], ["search", "issues"]):
                print("[]")
            elif arguments[:2] == ["issue", "create"]:
                print("https://example.invalid/issues/22")
            else:
                print("")
        """)
        self._write_executable(bin_dir / "codex", """
            #!/usr/bin/env python3
            import json
            from pathlib import Path
            import sys

            arguments = sys.argv[1:]
            if arguments == ["--version"]:
                print("fake-codex 5.6")
            elif arguments == ["--help"]:
                print("exec")
            elif arguments == ["exec", "--help"]:
                print("--model --config model_reasoning_effort --sandbox workspace-write read-only --output-schema --output-last-message")
            elif arguments and arguments[0] == "exec":
                Path(arguments[arguments.index("--output-last-message") + 1]).write_text(json.dumps({"verdict": "DRY_RUN_OK"}), encoding="utf-8")
            else:
                raise SystemExit(2)
        """)
        self._write_executable(bin_dir / "systemctl", """
            #!/usr/bin/env python3
            import os
            from pathlib import Path
            import sys

            Path(os.environ["SYSTEMCTL_LOG"]).open("a", encoding="utf-8").write(" ".join(sys.argv[1:]) + "\\n")
        """)
        self._write_executable(bin_dir / "git", """
            #!/usr/bin/env python3
            import os
            import sys

            arguments = sys.argv[1:]
            repository = {repo!r}
            if arguments[:2] == ["-C", repository]:
                remainder = arguments[2:]
                if remainder == ["remote", "get-url", "origin"]:
                    print("https://github.com/ddd99-debug/single-far-field-root.git")
                    raise SystemExit(0)
                if remainder == ["fetch", "--prune", "origin"]:
                    raise SystemExit(0)
                if remainder == ["rev-parse", "--verify", "origin/main^{{commit}}"]:
                    print("1111111111111111111111111111111111111111")
                    raise SystemExit(0)
            os.execv({real_git!r}, [{real_git!r}, *arguments])
        """.format(repo=str(repo), real_git=self.real_git))

        config_home, state_home = root / "config", root / "state"
        environment = os.environ.copy()
        environment.update({
            "PATH": str(bin_dir) + os.pathsep + environment["PATH"],
            "HOME": str(root / "home"),
            "XDG_CONFIG_HOME": str(config_home),
            "XDG_STATE_HOME": str(state_home),
            "SYSTEMCTL_LOG": str(root / "systemctl.log"),
        })
        return _TemporaryFixture(temporary, (temporary, repo, unrelated, environment, root / "systemctl.log"))

    def _run_without_pythonpath(self, command: list[str], cwd: Path, environment: dict[str, str], minimal: bool = False) -> subprocess.CompletedProcess[str]:
        if minimal:
            environment = {
                "PATH": environment["PATH"],
                "HOME": environment["HOME"],
                "XDG_CONFIG_HOME": environment["XDG_CONFIG_HOME"],
                "XDG_STATE_HOME": environment["XDG_STATE_HOME"],
                "SYSTEMCTL_LOG": environment["SYSTEMCTL_LOG"],
                "SFF_AUTOPILOT_PYTHON": sys.executable,
            }
        return subprocess.run(
            ["env", "-u", "PYTHONPATH", *command], cwd=cwd, env=environment,
            text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )

    def _install(self, repo: Path, cwd: Path, environment: dict[str, str], role: str) -> Path:
        install_environment = environment.copy()
        install_environment["FAKE_GH_LOGIN"] = "ddd99-debug" if role == "A" else "yuezidd-eng"
        result = self._run_without_pythonpath(
            ["bash", str(repo / "automation" / "install_device_{}.sh".format(role.lower())), "--repo", str(repo)],
            cwd, install_environment,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        config = Path(environment["XDG_CONFIG_HOME"]) / "sff-autopilot" / "config.toml"
        self.assertTrue(config.is_file())
        return config

    def test_installers_start_from_repository_root_without_pythonpath(self):
        for role in ("A", "B"):
            with self.subTest(role=role), self._fixture() as fixture:
                temporary, repo, _unrelated, environment, systemctl_log = fixture
                self._install(repo, repo, environment, role)
                calls = systemctl_log.read_text(encoding="utf-8")
                self.assertIn("--user daemon-reload", calls)
                self.assertNotIn("enable --now", calls)

    def test_installers_start_from_unrelated_directory_without_pythonpath(self):
        for role in ("A", "B"):
            with self.subTest(role=role), self._fixture() as fixture:
                temporary, repo, unrelated, environment, systemctl_log = fixture
                self._install(repo, unrelated, environment, role)
                calls = systemctl_log.read_text(encoding="utf-8")
                self.assertIn("--user daemon-reload", calls)
                self.assertNotIn("enable --now", calls)

    def test_run_once_uses_package_imports_under_minimal_environment(self):
        with self._fixture() as fixture:
            temporary, repo, unrelated, environment, _systemctl_log = fixture
            config = self._install(repo, repo, environment, "B")
            result = self._run_without_pythonpath(
                ["bash", str(repo / "automation" / "run_once.sh"), "--config", str(config)],
                unrelated, environment, minimal=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_smoke_helper_uses_package_imports_under_minimal_environment(self):
        with self._fixture() as fixture:
            temporary, repo, unrelated, environment, _systemctl_log = fixture
            self._install(repo, repo, environment, "B")
            result = self._run_without_pythonpath(
                ["bash", str(repo / "automation" / "run_once.sh"), "--smoke-test-issue"],
                unrelated, environment, minimal=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("queued one harmless Device B smoke-test issue", result.stdout)


if __name__ == "__main__":
    unittest.main()
