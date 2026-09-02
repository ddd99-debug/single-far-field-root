"""Subprocess regressions for package-safe automation shell entrypoints."""
from __future__ import annotations

import json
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

from automation.labels import ALL_LABELS, SMOKE_ISSUE_LABELS
from automation.dispatcher import Config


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


@unittest.skipIf(os.name == "nt", "published installers target a POSIX Bash/systemd host")
class PackageEntrypointSubprocessTests(unittest.TestCase):
    """Exercise the published wrappers without ambient Python import state."""

    def setUp(self) -> None:
        self.source_root = Path(__file__).resolve().parents[1]
        self.real_git = shutil.which("git")
        if self.real_git is None:
            self.fail("git is required for the shell-entrypoint regression fixtures")
        self.bash = shutil.which("bash")
        if os.name == "nt":
            git_root = Path(self.real_git).resolve().parents[1]
            bundled_bash = git_root / "bin" / "bash.exe"
            if bundled_bash.is_file():
                self.bash = str(bundled_bash)
        if self.bash is None:
            self.fail("bash is required for the shell-entrypoint regression fixtures")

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
        python_shebang = "#!{}".format(sys.executable.replace("\\", "/")) if os.name == "nt" else "#!/usr/bin/env python3"

        def write_python(path: Path, content: str) -> None:
            source = content.replace("#!/usr/bin/env python3", python_shebang, 1)
            if os.name == "nt":
                program = path.with_suffix(".py")
                program.write_text(textwrap.dedent(source).lstrip(), encoding="utf-8")
                command = path.with_suffix(".cmd")
                command.write_text(
                    '@echo off\r\n"{}" "{}" %*\r\n'.format(sys.executable, program),
                    encoding="utf-8",
                )
            else:
                self._write_executable(path, source)

        self._write_executable(bin_dir / "python3", """
            #!/usr/bin/env bash
            exec \"{}\" \"$@\"
        """.format(sys.executable.replace("\\", "/")))

        write_python(bin_dir / "gh", """
            #!/usr/bin/env python3
            import json
            import os
            import sys
            from pathlib import Path

            arguments = sys.argv[1:]
            state_path = Path(os.environ["FAKE_GH_STATE"])
            log_path = Path(os.environ["FAKE_GH_LOG"])

            def state():
                return json.loads(state_path.read_text(encoding="utf-8"))

            def save(value):
                state_path.write_text(json.dumps(value, sort_keys=True), encoding="utf-8")

            def log(value):
                with log_path.open("a", encoding="utf-8") as handle:
                    handle.write(value + "\\n")

            if arguments[:2] == ["api", "user"]:
                print(os.environ.get("FAKE_GH_LOGIN", "yuezidd-eng"))
            elif arguments[:2] == ["api", "repos/ddd99-debug/single-far-field-root"]:
                print("ddd99-debug/single-far-field-root")
            elif (arguments and arguments[0] == "api" and len(arguments) > 1 and
                  arguments[1].startswith("repos/ddd99-debug/single-far-field-root/issues?")):
                value = state()
                rows = value.get("issues", [])
                if "state=open" in arguments[1]:
                    rows = [item for item in rows if item.get("state") == "OPEN"]
                print(json.dumps(rows))
            elif arguments[:2] == ["label", "list"]:
                value = state()
                value["label_list_calls"] += 1
                mismatch = os.environ.get("FAKE_GH_REREAD_MISMATCH", "")
                if mismatch and value["label_list_calls"] >= 2:
                    value["labels"] = [name for name in value["labels"] if name != mismatch]
                save(value)
                print(json.dumps([{"name": name} for name in value["labels"]]))
            elif arguments[:2] == ["label", "create"]:
                name = arguments[2]
                if os.environ.get("FAKE_GH_CREATE_FAILURE") == name:
                    print("refused to create label", file=sys.stderr)
                    raise SystemExit(1)
                value = state()
                if name not in value["labels"]:
                    value["labels"].append(name)
                    value["label_creates"].append(name)
                save(value)
                log("label create " + name)
            elif arguments[:2] in (["issue", "list"], ["pr", "list"], ["search", "issues"]):
                print("[]")
            elif arguments[:2] == ["issue", "create"]:
                labels = [arguments[index + 1] for index, value in enumerate(arguments[:-1]) if value == "--label"]
                missing = [name for name in labels if name not in state()["labels"]]
                if missing:
                    print("could not add label: {!r} not found".format(missing[0]), file=sys.stderr)
                    raise SystemExit(1)
                value = state()
                value["issues_created"] += 1
                number = 21 + value["issues_created"]
                value.setdefault("issues", []).append({
                    "number": number,
                    "title": arguments[arguments.index("--title") + 1],
                    "body": arguments[arguments.index("--body") + 1],
                    "labels": [{"name": name} for name in labels],
                    "assignees": [{"login": arguments[arguments.index("--assignee") + 1]}],
                    "author": {"login": os.environ.get("FAKE_GH_LOGIN", "yuezidd-eng")},
                    "user": {"login": os.environ.get("FAKE_GH_LOGIN", "yuezidd-eng")},
                    "state": "OPEN", "created_at": "2026-09-02T00:00:00Z",
                    "html_url": "https://example.invalid/issues/{}".format(number),
                })
                save(value)
                log("issue create")
                print("https://example.invalid/issues/{}".format(number))
            elif arguments[:2] == ["issue", "view"]:
                number = int(arguments[2])
                found = next(item for item in state().get("issues", []) if item["number"] == number)
                print(json.dumps(found))
            else:
                print("")
        """)
        write_python(bin_dir / "codex", """
            #!/usr/bin/env python3
            import json
            import os
            from pathlib import Path
            import sys

            arguments = sys.argv[1:]
            with Path(os.environ["FAKE_CODEX_LOG"]).open("a", encoding="utf-8") as handle:
                handle.write(json.dumps(arguments) + "\\n")
            if arguments == ["--version"]:
                print("codex-cli 0.144.0")
            elif arguments == ["--help"]:
                print("exec")
            elif arguments == ["exec", "--help"]:
                print("--model --config <key=value> --sandbox --output-schema --output-last-message")
            elif arguments and arguments[0] == "exec":
                Path(arguments[arguments.index("--output-last-message") + 1]).write_text(json.dumps({"verdict": "DRY_RUN_OK"}), encoding="utf-8")
            else:
                raise SystemExit(2)
        """)
        write_python(bin_dir / "systemctl", """
            #!/usr/bin/env python3
            import os
            from pathlib import Path
            import sys

            Path(os.environ["SYSTEMCTL_LOG"]).open("a", encoding="utf-8").write(" ".join(sys.argv[1:]) + "\\n")
        """)
        write_python(bin_dir / "git", """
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
        github_state = root / "github-state.json"
        github_state.write_text(json.dumps({
            "issues_created": 0, "issues": [], "label_creates": [],
            "label_list_calls": 0, "labels": [],
        }), encoding="utf-8")
        environment = os.environ.copy()
        environment.update({
            "PATH": str(bin_dir) + os.pathsep + environment["PATH"],
            "HOME": str(root / "home"),
            "XDG_CONFIG_HOME": str(config_home),
            "XDG_STATE_HOME": str(state_home),
            "SYSTEMCTL_LOG": str(root / "systemctl.log"),
            "FAKE_GH_LOG": str(root / "github.log"),
            "FAKE_GH_STATE": str(github_state),
            "FAKE_CODEX_LOG": str(root / "codex.log"),
        })
        return _TemporaryFixture(temporary, (temporary, repo, unrelated, environment, root / "systemctl.log"))

    @staticmethod
    def _github_state(environment: dict[str, str]) -> dict[str, object]:
        return json.loads(Path(environment["FAKE_GH_STATE"]).read_text(encoding="utf-8"))

    @staticmethod
    def _set_github_state(environment: dict[str, str], value: dict[str, object]) -> None:
        Path(environment["FAKE_GH_STATE"]).write_text(json.dumps(value, sort_keys=True), encoding="utf-8")

    @staticmethod
    def _codex_calls(environment: dict[str, str]) -> list[list[str]]:
        path = Path(environment["FAKE_CODEX_LOG"])
        return [] if not path.exists() else [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]

    def _run_without_pythonpath(self, command: list[str], cwd: Path, environment: dict[str, str], minimal: bool = False) -> subprocess.CompletedProcess[str]:
        if minimal:
            environment = {
                "PATH": environment["PATH"],
                "HOME": environment["HOME"],
                "XDG_CONFIG_HOME": environment["XDG_CONFIG_HOME"],
                "XDG_STATE_HOME": environment["XDG_STATE_HOME"],
                "SYSTEMCTL_LOG": environment["SYSTEMCTL_LOG"],
                "FAKE_GH_LOG": environment["FAKE_GH_LOG"],
                "FAKE_GH_STATE": environment["FAKE_GH_STATE"],
                "FAKE_CODEX_LOG": environment["FAKE_CODEX_LOG"],
                "SFF_AUTOPILOT_PYTHON": sys.executable,
            }
        environment.pop("PYTHONPATH", None)
        if os.name == "nt":
            command_line = [self.bash, *[part.replace("\\", "/") for part in command[1:]]]
        else:
            command_line = ["env", "-u", "PYTHONPATH", *command]
        return subprocess.run(
            command_line, cwd=cwd, env=environment,
            text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )

    def _install_result(self, repo: Path, cwd: Path, environment: dict[str, str], role: str) -> subprocess.CompletedProcess[str]:
        install_environment = environment.copy()
        install_environment["FAKE_GH_LOGIN"] = "ddd99-debug" if role == "A" else "yuezidd-eng"
        return self._run_without_pythonpath(
            ["bash", str(repo / "automation" / "install_device_{}.sh".format(role.lower())), "--repo", str(repo)],
            cwd, install_environment,
        )

    def _install(self, repo: Path, cwd: Path, environment: dict[str, str], role: str) -> Path:
        result = self._install_result(repo, cwd, environment, role)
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
                self.assertEqual(set(self._github_state(environment)["labels"]), set(ALL_LABELS))

    def test_installers_start_from_unrelated_directory_without_pythonpath(self):
        for role in ("A", "B"):
            with self.subTest(role=role), self._fixture() as fixture:
                temporary, repo, unrelated, environment, systemctl_log = fixture
                self._install(repo, unrelated, environment, role)
                calls = systemctl_log.read_text(encoding="utf-8")
                self.assertIn("--user daemon-reload", calls)
                self.assertNotIn("enable --now", calls)

    def test_staged_installers_regenerate_absolute_shell_free_validation_arrays(self):
        for role in ("A", "B"):
            with self.subTest(role=role), self._fixture() as fixture:
                _temporary, repo, _unrelated, environment, _systemctl_log = fixture
                config_path = self._install(repo, repo, environment, role)
                config = Config.from_toml(config_path)
                python_binary = str((Path(environment["PATH"].split(os.pathsep)[0]) / "python3").resolve())
                self.assertEqual(config.python_binary, python_binary)
                self.assertEqual(config.validations["python_compile"][0], python_binary)
                self.assertEqual(
                    config.validations["autopilot_tests"],
                    [python_binary, "-m", "unittest", "discover", "-v", "-s", "tests", "-p", "test_autopilot_*.py"],
                )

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
            self.assertEqual(self._github_state(environment)["issues_created"], 1)

    def test_staged_install_b_creates_all_16_labels(self):
        with self._fixture() as fixture:
            _temporary, repo, _unrelated, environment, _systemctl_log = fixture
            self._install(repo, repo, environment, "B")
            state = self._github_state(environment)
            self.assertEqual(set(state["labels"]), set(ALL_LABELS))
            self.assertEqual(tuple(state["label_creates"]), ALL_LABELS)

    def test_staged_install_a_idempotently_verifies_all_16_labels(self):
        with self._fixture() as fixture:
            _temporary, repo, _unrelated, environment, _systemctl_log = fixture
            self._install(repo, repo, environment, "B")
            creates = tuple(self._github_state(environment)["label_creates"])
            self._install(repo, repo, environment, "A")
            state = self._github_state(environment)
            self.assertEqual(set(state["labels"]), set(ALL_LABELS))
            self.assertEqual(tuple(state["label_creates"]), creates)

    def test_second_install_creates_no_duplicate_labels(self):
        with self._fixture() as fixture:
            _temporary, repo, _unrelated, environment, _systemctl_log = fixture
            self._install(repo, repo, environment, "B")
            first_creates = tuple(self._github_state(environment)["label_creates"])
            self._install(repo, repo, environment, "B")
            state = self._github_state(environment)
            self.assertEqual(tuple(state["label_creates"]), first_creates)
            self.assertEqual(len(state["labels"]), len(ALL_LABELS))

    def test_partial_label_set_is_repaired(self):
        with self._fixture() as fixture:
            _temporary, repo, _unrelated, environment, _systemctl_log = fixture
            state = self._github_state(environment)
            state["labels"] = list(ALL_LABELS[:3])
            self._set_github_state(environment, state)
            self._install(repo, repo, environment, "B")
            repaired = self._github_state(environment)
            self.assertEqual(set(repaired["labels"]), set(ALL_LABELS))
            self.assertEqual(tuple(repaired["label_creates"]), ALL_LABELS[3:])

    def test_label_create_failure_fails_closed(self):
        with self._fixture() as fixture:
            _temporary, repo, _unrelated, environment, systemctl_log = fixture
            failure_environment = environment.copy()
            failure_environment["FAKE_GH_CREATE_FAILURE"] = ALL_LABELS[5]
            result = self._install_result(repo, repo, failure_environment, "B")
            self.assertEqual(result.returncode, 2)
            self.assertIn("CHECKPOINT: gh failed: refused to create label", result.stderr)
            self.assertFalse(systemctl_log.exists())
            self.assertNotIn(ALL_LABELS[5], self._github_state(environment)["labels"])

    def test_label_reread_mismatch_fails_closed(self):
        with self._fixture() as fixture:
            _temporary, repo, _unrelated, environment, systemctl_log = fixture
            mismatch_environment = environment.copy()
            mismatch_environment["FAKE_GH_REREAD_MISMATCH"] = ALL_LABELS[-1]
            result = self._install_result(repo, repo, mismatch_environment, "B")
            self.assertEqual(result.returncode, 2)
            self.assertIn("LABEL_BOOTSTRAP_INCOMPLETE", result.stderr)
            self.assertFalse(systemctl_log.exists())

    def test_probe_initialization_runs_zero_research_tasks(self):
        with self._fixture() as fixture:
            _temporary, repo, _unrelated, environment, _systemctl_log = fixture
            self._install(repo, repo, environment, "B")
            state = self._github_state(environment)
            self.assertEqual(state["issues_created"], 0)
            log_path = Path(environment["FAKE_GH_LOG"])
            self.assertEqual(
                log_path.read_text(encoding="utf-8").splitlines(),
                ["label create " + name for name in ALL_LABELS],
            )

    def test_probe_initialization_uses_cached_profiles_without_extra_codex_dry_run(self):
        with self._fixture() as fixture:
            _temporary, repo, _unrelated, environment, _systemctl_log = fixture
            self._install(repo, repo, environment, "B")
            first_call_count = len(self._codex_calls(environment))
            self._install(repo, repo, environment, "B")
            repeated_calls = self._codex_calls(environment)[first_call_count:]
            self.assertFalse(any(call[:2] == ["exec", "--model"] for call in repeated_calls))

    def test_smoke_helper_missing_labels_is_label_bootstrap_incomplete(self):
        with self._fixture() as fixture:
            _temporary, repo, unrelated, environment, _systemctl_log = fixture
            self._install(repo, repo, environment, "B")
            state = self._github_state(environment)
            state["labels"] = [name for name in state["labels"] if name != SMOKE_ISSUE_LABELS[0]]
            self._set_github_state(environment, state)
            result = self._run_without_pythonpath(
                ["bash", str(repo / "automation" / "run_once.sh"), "--smoke-test-issue"],
                unrelated, environment, minimal=True,
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("LABEL_BOOTSTRAP_INCOMPLETE", result.stdout)
            self.assertEqual(self._github_state(environment)["issues_created"], 0)

    def test_timers_remain_disabled_during_staged_label_install(self):
        with self._fixture() as fixture:
            _temporary, repo, _unrelated, environment, systemctl_log = fixture
            self._install(repo, repo, environment, "B")
            calls = systemctl_log.read_text(encoding="utf-8")
            self.assertIn("--user daemon-reload", calls)
            self.assertNotIn("enable --now", calls)


if __name__ == "__main__":
    unittest.main()
