"""Regressions for shell-free validation and base-qualified smoke retries."""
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
from unittest import mock

from automation.bootstrap import BootstrapError, bootstrap
from automation.codex_runner import Profile
from automation.dispatcher import Config, DispatchError, Dispatcher, VALIDATION_DIAGNOSTIC_LIMIT
from automation.labels import ALL_LABELS
from automation.smoke_contract import branch_for_base, fields_with_digest, issue_body, marker, verifies
from automation.state_machine import JobRecord
from automation.task_parser import parse_task
from automation.worktrees import author_worktree


REPOSITORY = "ddd99-debug/single-far-field-root"


def _git(directory: Path, *arguments: str) -> str:
    return subprocess.run(
        ["git", *arguments], cwd=directory, check=True, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    ).stdout.strip()


def _profiles() -> dict[str, Profile]:
    return {
        name: Profile(name, name, ("exec", name), ("probe", name), mode, False, False)
        for name, mode in {
            "math_author": "workspace-write",
            "math_planner": "read-only",
            "math_audit": "read-only",
            "infra": "workspace-write",
            "mechanical": "workspace-write",
        }.items()
    }


def _config(root: Path, validations: dict[str, list[str]] | None = None) -> Config:
    return Config(
        "B", REPOSITORY, root / "clone", "yuezidd-eng", "gh", "codex",
        root / "worktrees", root / "state", root / "events", 1, 2, 3,
        False, False, ["disabled"], _profiles(), validations or {},
        {
            "MATHEMATICAL": ("Validate research PR policy",),
            "INFRASTRUCTURE": ("Validate research PR policy", "test"),
        },
        sys.executable,
    )


def _task(validation: str = "", base: str = "a" * 40) -> object:
    validations = "VALIDATIONS = {}\n".format(validation) if validation else ""
    return parse_task(
        """TASK_ID = INFRA-490
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = {base}
TARGET_BRANCH = infra/validation-repair
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = automation/**
TASK_KIND = INFRASTRUCTURE
EXPECTED_PR_AUTHOR = yuezidd-eng
{validations}""".format(base=base, validations=validations)
    )


class _QueueGitHub:
    def __init__(self, issues: list[dict[str, object]]):
        self.issues = issues
        self.label_edits: list[tuple[int, tuple[str, ...], tuple[str, ...]]] = []
        self.comments: list[str] = []

    def list_issues(self, _assignee: str, labels: tuple[str, ...]) -> list[dict[str, object]]:
        if labels != ("agent:B-author",):
            return []
        values: list[dict[str, object]] = []
        for issue in self.issues:
            value = dict(issue)
            value.setdefault("author", {"login": "ddd99-debug"})
            value.setdefault("assignees", [{"login": "yuezidd-eng"}])
            value.setdefault("state", "OPEN")
            value.setdefault("labels", [
                {"name": "agent:B-author"}, {"name": "autopilot:queued"},
                {"name": "canonical:forbidden"},
            ])
            values.append(value)
        return values

    def issue(self, number: int) -> dict[str, object]:
        for issue in self.list_issues("", ("agent:B-author",)):
            if int(issue["number"]) == number:
                return issue
        raise AssertionError("fixture Issue was not found")

    def edit_issue_labels(self, number: int, add=(), remove=()) -> None:
        self.label_edits.append((number, tuple(add), tuple(remove)))

    def issue_comment_with_marker(self, _number: int, _marker: str) -> bool:
        return False

    def comment_issue(self, _number: int, body: str) -> None:
        self.comments.append(body)


class _MemoryLedger:
    def __init__(self):
        self.records: dict[str, JobRecord] = {}

    @staticmethod
    def key(repository: str, issue_number: int, task_id: str, action: str, head: str = "") -> str:
        return "|".join((repository, str(issue_number), task_id, action, head))

    def get(self, key: str) -> JobRecord:
        return self.records.get(key, JobRecord())

    def update(self, key: str, record: JobRecord) -> None:
        self.records[key] = record

    def contains(self, key: str) -> bool:
        return key in self.records

    def store_model_checkpoint(self, key, action, input_sha, head, result) -> None:
        record = self.get(key)
        record.model_checkpoint = {
            "action": action, "input_sha256": input_sha,
            "worktree_head": head, "result": dict(result),
            "result_sha256": "0" * 64,
        }
        self.update(key, record)


class ShellFreeValidationTests(unittest.TestCase):
    def _generated_config(self, root: Path) -> tuple[Path, Path]:
        repository = root / "repository"
        _git(root, "init", "--initial-branch=main", str(repository))
        (repository / "tests").mkdir()
        (repository / "tests" / "test_autopilot_generated.py").write_text(
            "import unittest\n\nclass Generated(unittest.TestCase):\n    def test_ok(self): self.assertTrue(True)\n",
            encoding="utf-8",
        )
        with mock.patch("automation.bootstrap._require_exact_syntax", return_value="--config"):
            config = bootstrap(
                repository, "B", "yuezidd-eng", "unused", root / "config",
                root / "state", python_binary=sys.executable, validate_profiles=False,
            )
        return repository, config

    def test_generated_discovery_is_shell_free_absolute_and_runs_from_parsed_toml(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repository, config_path = self._generated_config(root)
            parsed = Config.from_toml(config_path)
            expected = [
                sys.executable, "-m", "unittest", "discover", "-v", "-s",
                "tests", "-p", "test_autopilot_*.py",
            ]
            self.assertEqual(parsed.validations["autopilot_tests"], expected)
            self.assertEqual(parsed.validations["python_compile"][0], sys.executable)
            for command in parsed.validations.values():
                self.assertEqual(command[0], sys.executable)
                self.assertNotIn("python3", command)
                self.assertFalse(any(part in {"bash", "sh", "eval"} for part in command))

            dispatcher = Dispatcher(parsed)
            task = _task("autopilot_tests")
            injected = {
                "PYTHONPATH": str(root / "injected-path"),
                "PYTHONHOME": str(root / "injected-home"),
                "PYTHONSTARTUP": str(root / "startup.py"),
                "PYTHONUTF8": "1",
                "GITHUB_TOKEN": "github-token-must-not-reach-validation",
                "AWS_ACCESS_KEY_ID": "access-key-must-not-reach-validation",
                "SFF_CREDENTIAL": "credential-must-not-reach-validation",
                "SSH_AUTH_SOCK": str(root / "ssh-agent.sock"),
                "LANG": "C.UTF-8",
                "ISSUE61_ORDINARY_OS_VARIABLE": "retained",
            }
            with mock.patch.dict(os.environ, injected, clear=False), \
                 mock.patch("automation.dispatcher.subprocess.run", wraps=subprocess.run) as run:
                dispatcher._run_validations(repository, task)
            validation_calls = [call for call in run.call_args_list if call.args and call.args[0] == expected]
            self.assertEqual(len(validation_calls), 1)
            call = validation_calls[0]
            self.assertIs(call.kwargs["shell"], False)
            self.assertEqual(call.kwargs["cwd"], repository)
            self.assertEqual(call.kwargs["stdin"], subprocess.DEVNULL)
            environment = call.kwargs["env"]
            self.assertEqual(environment["PYTHONDONTWRITEBYTECODE"], "1")
            self.assertEqual(environment["PYTHONHASHSEED"], "0")
            self.assertEqual(environment["PATH"], os.environ["PATH"])
            self.assertEqual(environment["HOME"], os.environ["HOME"])
            self.assertEqual(environment["LANG"], "C.UTF-8")
            self.assertEqual(environment["ISSUE61_ORDINARY_OS_VARIABLE"], "retained")
            for variable in (
                "PYTHONPATH", "PYTHONHOME", "PYTHONSTARTUP", "PYTHONUTF8",
                "GITHUB_TOKEN", "AWS_ACCESS_KEY_ID", "SFF_CREDENTIAL", "SSH_AUTH_SOCK",
            ):
                self.assertNotIn(variable, environment)
            self.assertFalse(list(repository.rglob("__pycache__")))

    def test_bootstrap_rejects_an_ambient_python_validation_executable(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repository, _config_path = self._generated_config(root)
            with self.assertRaisesRegex(BootstrapError, "absolute executable"):
                bootstrap(
                    repository, "B", "yuezidd-eng", "unused", root / "other-config",
                    root / "other-state", python_binary="python3", validate_profiles=False,
                )

    def test_clean_repository_and_smoke_output_worktree_run_the_generated_discovery(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repository, config_path = self._generated_config(root)
            _git(repository, "add", ".")
            _git(repository, "-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid", "commit", "-m", "base")
            base = _git(repository, "rev-parse", "HEAD")
            _git(repository, "update-ref", "refs/remotes/origin/main", base)
            dispatcher = Dispatcher(Config.from_toml(config_path))
            task = _task("autopilot_tests", base)
            dispatcher._run_validations(repository, task)

            stale_v2 = author_worktree(
                repository, root / "worktrees", "static-v2", "infra/autopilot-smoke-output", base,
            )
            (stale_v2 / "retained.txt").write_text("forensic bytes\n", encoding="utf-8")
            v3_branch = branch_for_base(base)
            smoke_worktree = author_worktree(repository, root / "worktrees", "v3", v3_branch, base)
            (smoke_worktree / "automation" / "smoke-output").mkdir(parents=True)
            (smoke_worktree / "automation" / "smoke-output" / "proof.txt").write_text("safe\n", encoding="utf-8")
            dispatcher._run_validations(smoke_worktree, task)
            self.assertNotEqual(stale_v2, smoke_worktree)
            self.assertEqual(_git(stale_v2, "branch", "--show-current"), "infra/autopilot-smoke-output")
            self.assertEqual(_git(smoke_worktree, "branch", "--show-current"), v3_branch)

    def test_validation_failure_has_bounded_redacted_head_tail_diagnostic_and_block_comment(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            script = textwrap.dedent("""\
                import sys
                print("HEAD-START token=" + "x" * 40)
                print("person" + "@example.invalid")
                print("q" * 9000)
                print("FAIL: test_tail (tests.TestTail)", file=sys.stderr)
                print("Traceback (most recent call last):", file=sys.stderr)
                print('  File "tests/test_tail.py", line 9, in test_tail', file=sys.stderr)
                print("ValueError: retained failure tail", file=sys.stderr)
                print("Ran 113 tests in 1.000s", file=sys.stderr)
                print("FAILED (failures=1)", file=sys.stderr)
                raise SystemExit(7)
            """)
            command = [
                sys.executable, "-c", script,
            ]
            dispatcher = Dispatcher(_config(root, {"failing": command}))
            task = _task("failing")
            with self.assertRaises(DispatchError) as raised:
                dispatcher._run_validations(root, task)
            diagnostic = str(raised.exception)
            self.assertIn("failing (exit 7)", diagnostic)
            self.assertIn("HEAD-START token=[REDACTED]", diagnostic)
            self.assertIn("token=[REDACTED]", diagnostic)
            self.assertIn("[REDACTED_EMAIL]", diagnostic)
            self.assertIn("[output truncated; head and tail retained]", diagnostic)
            self.assertIn("FAIL: test_tail", diagnostic)
            self.assertIn("Traceback (most recent call last):", diagnostic)
            self.assertIn("ValueError: retained failure tail", diagnostic)
            self.assertIn("Ran 113 tests in 1.000s", diagnostic)
            self.assertIn("FAILED (failures=1)", diagnostic)
            self.assertNotIn("x" * 40, diagnostic)
            self.assertNotIn("person@example.invalid", diagnostic)
            self.assertLessEqual(len(diagnostic), VALIDATION_DIAGNOSTIC_LIMIT)

            github = _QueueGitHub([])
            dispatcher.github = github
            dispatcher.ledger = _MemoryLedger()
            dispatcher._block({"number": 49}, task, "B-author", diagnostic)
            self.assertEqual(len(github.comments), 1)
            self.assertIn("CHECKPOINT: configured validation failed", github.comments[0])
            self.assertIn("FAIL: test_tail", github.comments[0])
            self.assertIn("FAILED (failures=1)", github.comments[0])
            self.assertNotIn("x" * 40, github.comments[0])
            self.assertNotIn("person@example.invalid", github.comments[0])
            comment_body = github.comments[0].split("\n", 1)[1]
            self.assertLessEqual(len(comment_body), VALIDATION_DIAGNOSTIC_LIMIT + len("CHECKPOINT: "))

    def test_nonzero_validation_exit_blocks_without_retry(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            dispatcher = Dispatcher(_config(root, {"failing": [sys.executable, "-c", "raise SystemExit(17)"]}))
            task = _task("failing")
            result = subprocess.CompletedProcess(dispatcher.config.validations["failing"], 17, "", "")
            with mock.patch("automation.dispatcher.subprocess.run", return_value=result) as run:
                with self.assertRaisesRegex(DispatchError, "failing \\(exit 17\\)"):
                    dispatcher._run_validations(root, task)
            self.assertEqual(run.call_count, 1)

    def test_validation_timeout_and_missing_executable_are_distinct_checkpoints(self):
        dispatcher = Dispatcher(_config(Path(tempfile.mkdtemp()), {"profile": [sys.executable, "-c", "pass"]}))
        task = _task("profile")
        with mock.patch("automation.dispatcher.subprocess.run", side_effect=subprocess.TimeoutExpired(["x"], 1)):
            with self.assertRaisesRegex(DispatchError, "timed out: profile"):
                dispatcher._run_validations(Path.cwd(), task)
        with mock.patch("automation.dispatcher.subprocess.run", side_effect=OSError("missing")):
            with self.assertRaisesRegex(DispatchError, "executable is unavailable: profile"):
                dispatcher._run_validations(Path.cwd(), task)

    def test_validation_failure_creates_no_commit_push_or_pr(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            dispatcher = Dispatcher(_config(root, {"failing": [sys.executable, "-c", "raise SystemExit(1)"]}))
            task = _task("failing")
            issue = {"number": 491, "labels": [{"name": "autopilot:queued"}], "body": ""}
            github = _QueueGitHub([])
            dispatcher.github = github
            dispatcher.ledger = _MemoryLedger()
            result = {
                "verdict": "SUCCESS", "commit_message": "fixture", "pr_body": "fixture",
                "pr_title": "fixture",
            }
            with mock.patch("automation.dispatcher.fetch_and_verify"), \
                 mock.patch("automation.dispatcher.verify_base"), \
                 mock.patch("automation.dispatcher.author_worktree", return_value=root), \
                 mock.patch("automation.dispatcher.current_head", return_value=task.base_commit), \
                 mock.patch("automation.dispatcher.changed_paths", return_value=[]), \
                 mock.patch.object(dispatcher.codex, "run", return_value=result), \
                 mock.patch.object(dispatcher, "_ensure_clean_allowed", return_value=["automation/ok.py"]), \
                 mock.patch.object(dispatcher, "_run_validations", side_effect=DispatchError("configured validation failed")), \
                 mock.patch("automation.dispatcher.stage_and_validate") as stage, \
                 mock.patch("automation.dispatcher.commit_all") as commit, \
                 mock.patch("automation.dispatcher.push") as push:
                with self.assertRaisesRegex(DispatchError, "configured validation failed"):
                    dispatcher._author(issue, task, "B-author")
            stage.assert_not_called()
            commit.assert_not_called()
            push.assert_not_called()
            self.assertFalse(hasattr(github, "create_pull"))


class DispatcherExitStatusTests(unittest.TestCase):
    def _dispatcher(self, root: Path, issues: list[dict[str, object]]) -> tuple[Dispatcher, _QueueGitHub]:
        dispatcher = Dispatcher(_config(root))
        dispatcher.ledger = _MemoryLedger()
        github = _QueueGitHub(issues)
        dispatcher.github = github
        return dispatcher, github

    def test_idle_and_successful_cycles_exit_zero(self):
        with tempfile.TemporaryDirectory() as temporary:
            dispatcher, _github = self._dispatcher(Path(temporary), [])
            with mock.patch.object(dispatcher, "verify_environment"), mock.patch.object(dispatcher, "_post_merge_planner_trigger"):
                self.assertEqual(dispatcher._run_once_locked(), 0)

        with tempfile.TemporaryDirectory() as temporary:
            task = _task()
            issue = {"number": 492, "body": "\n".join("{} = {}".format(k, v) for k, v in task.raw.items())}
            dispatcher, _github = self._dispatcher(Path(temporary), [issue])
            with mock.patch.object(dispatcher, "verify_environment"), \
                 mock.patch.object(dispatcher, "_post_merge_planner_trigger"), \
                 mock.patch.object(dispatcher, "_dispatch_one"):
                self.assertEqual(dispatcher._run_once_locked(), 0)

    def test_caught_blocked_task_exits_nonzero_and_records_blocked(self):
        with tempfile.TemporaryDirectory() as temporary:
            task = _task()
            issue = {"number": 493, "body": "\n".join("{} = {}".format(k, v) for k, v in task.raw.items())}
            dispatcher, github = self._dispatcher(Path(temporary), [issue])
            with mock.patch.object(dispatcher, "verify_environment"), \
                 mock.patch.object(dispatcher, "_post_merge_planner_trigger"), \
                 mock.patch.object(dispatcher, "_dispatch_one", side_effect=DispatchError("fixture blocked")):
                self.assertEqual(dispatcher._run_once_locked(), 1)
            self.assertTrue(any("autopilot:blocked" in add for _number, add, _remove in github.label_edits))


class SmokeV3ContractTests(unittest.TestCase):
    def test_v3_branch_is_base_qualified_and_forgeries_are_rejected(self):
        base = "a" * 40
        fields = fields_with_digest(base)
        body = issue_body(base)
        self.assertEqual(fields["TARGET_BRANCH"], "infra/autopilot-smoke-output-" + base[:12])
        self.assertEqual(fields["SMOKE_CONTRACT_VERSION"], "v3")
        self.assertTrue(verifies(body, parse_task(body).raw, base))
        self.assertFalse(verifies(body, parse_task(body).raw, "b" * 40))
        self.assertFalse(verifies(body.replace(fields["TARGET_BRANCH"], "infra/autopilot-smoke-output"), parse_task(body.replace(fields["TARGET_BRANCH"], "infra/autopilot-smoke-output")).raw, base))
        self.assertFalse(verifies(body + "\n" + marker(base, fields["SMOKE_CONTRACT_SHA256"]), parse_task(body).raw, base))
        self.assertFalse(verifies(body.replace("smoke-test-v3", "smoke-test-v2"), parse_task(body).raw, base))
        for invalid in ("a" * 39, "A" * 40, "z" * 40):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                branch_for_base(invalid)


@unittest.skipIf(os.name == "nt", "the published wrapper is a POSIX Bash contract")
class RunOnceShellStatusTests(unittest.TestCase):
    def test_run_once_propagates_blocked_dispatch_status_without_commit_push_or_pr(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repository, bin_dir = root / "repo", root / "bin"
            shutil.copytree(Path(__file__).resolve().parents[1] / "automation", repository / "automation")
            for shell_source in (repository / "automation").rglob("*.sh"):
                shell_source.write_bytes(shell_source.read_bytes().replace(b"\r\n", b"\n"))
            (repository / ".git").mkdir()
            bin_dir.mkdir()
            issue = {
                "number": 494,
                "title": "blocked fixture",
                "body": """TASK_ID = INFRA-494
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
TARGET_BRANCH = infra/blocked-fixture
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = automation/**
TASK_KIND = INFRASTRUCTURE
EXPECTED_PR_AUTHOR = yuezidd-eng
""",
                "labels": [{"name": "agent:B-author"}, {"name": "autopilot:queued"}],
                "assignees": [{"login": "yuezidd-eng"}],
                "author": {"login": "ddd99-debug"},
                "state": "OPEN",
                "url": "https://example.invalid/issues/494",
            }
            state = root / "state.json"
            state.write_text(json.dumps({"issue": issue, "operations": [], "comments": []}), encoding="utf-8")
            fake_gh = bin_dir / "gh"
            fake_gh.write_text(textwrap.dedent("""\
                #!{python}
                import json, os, sys
                from pathlib import Path
                arguments = sys.argv[1:]
                state_path = Path(os.environ["ISSUE49_GH_STATE"])
                state = json.loads(state_path.read_text(encoding="utf-8"))
                def save():
                    state_path.write_text(json.dumps(state), encoding="utf-8")
                if arguments[:2] == ["api", "user"]:
                    print("yuezidd-eng")
                elif arguments[:2] == ["api", "repos/ddd99-debug/single-far-field-root"]:
                    print("ddd99-debug/single-far-field-root")
                elif arguments[:2] == ["label", "list"]:
                    print(json.dumps([{{"name": name}} for name in {labels!r}]))
                elif arguments[:2] == ["issue", "list"]:
                    print(json.dumps([state["issue"]] if "agent:B-author" in arguments else []))
                elif (arguments and arguments[0] == "api" and
                      "/issues?state=open&" in arguments[1]):
                    item = dict(state["issue"])
                    item.update({{"created_at": "2026-09-02T00:00:00Z",
                                 "html_url": item["url"], "user": item["author"]}})
                    print(json.dumps([item] if "agent%3AB-author" in arguments[1] else []))
                elif arguments[:2] == ["issue", "view"]:
                    print(json.dumps(state["issue"]))
                elif arguments[:2] == ["issue", "edit"]:
                    state["operations"].append("edit " + " ".join(arguments))
                    save()
                elif arguments[:2] == ["issue", "comment"]:
                    state["comments"].append({{"body": arguments[arguments.index("--body") + 1], "user": {{"login": "yuezidd-eng"}}}})
                    state["operations"].append("comment")
                    save()
                elif arguments and arguments[0] == "api" and "/comments" in arguments[1]:
                    print(json.dumps(state["comments"]))
                elif arguments[:2] in (["search", "issues"], ["pr", "list"]):
                    print("[]")
                else:
                    state["operations"].append("UNEXPECTED " + " ".join(arguments))
                    save()
                    raise SystemExit(91)
            """).format(python=sys.executable, labels=list(ALL_LABELS)), encoding="utf-8")
            fake_git = bin_dir / "git"
            fake_git.write_text(textwrap.dedent("""\
                #!{python}
                import sys
                arguments = sys.argv[1:]
                if arguments[:2] == ["-C", "{repo}"]:
                    arguments = arguments[2:]
                if arguments == ["remote", "get-url", "origin"]:
                    print("https://github.com/ddd99-debug/single-far-field-root.git")
                elif arguments == ["fetch", "--prune", "origin"]:
                    pass
                elif arguments[:2] == ["rev-parse", "--verify"]:
                    print("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa")
                elif arguments[:2] == ["merge-base", "--is-ancestor"]:
                    pass
                elif arguments == ["worktree", "list", "--porcelain"] or arguments == ["branch", "--format=%(refname:short)"]:
                    pass
                elif arguments[:3] == ["show-ref", "--verify", "--quiet"]:
                    raise SystemExit(1)
                elif arguments[:2] == ["worktree", "add"]:
                    print("forced worktree failure", file=sys.stderr)
                    raise SystemExit(1)
                else:
                    print("unexpected git " + " ".join(arguments), file=sys.stderr)
                    raise SystemExit(92)
            """).format(python=sys.executable, repo=repository), encoding="utf-8")
            for binary in (fake_gh, fake_git):
                binary.chmod(binary.stat().st_mode | stat.S_IXUSR)

            config = root / "config.toml"
            profile_tables = "\n".join(
                "[profile_capabilities.{name}]\nworkspace_mode = {mode!r}\nnetwork_enabled = false\nmerge_enabled = false\n".format(name=name, mode=mode)
                for name, mode in {
                    "math_author": "workspace-write", "math_planner": "read-only",
                    "math_audit": "read-only", "infra": "workspace-write",
                    "mechanical": "workspace-write",
                }.items()
            )
            profile_names = ["math_author", "math_planner", "math_audit", "infra", "mechanical"]
            config.write_text(textwrap.dedent("""\
                [autopilot]
                role = "B"
                repository = "ddd99-debug/single-far-field-root"
                clone_path = {repo}
                github_login = "yuezidd-eng"
                gh_binary = {gh}
                codex_binary = {codex}
                python_binary = {python}
                worktree_root = {worktrees}
                state_dir = {state}
                event_dir = {events}
                planner_enabled = false
                rethlas_enabled = false
                rethlas_command = ["disabled"]
                [autopilot.required_checks]
                MATHEMATICAL = ["Validate research PR policy"]
                INFRASTRUCTURE = ["Validate research PR policy", "test"]
                [profiles]
                {profiles}
                [profile_args]
                {args}
                [profile_probes]
                {args}
                [validations]
                autopilot_tests = [{python}, "-m", "unittest", "discover", "-v", "-s", "tests", "-p", "test_autopilot_*.py"]
                {capabilities}
            """).format(
                repo=json.dumps(str(repository)), gh=json.dumps(str(fake_gh)), codex=json.dumps("/bin/true"),
                python=json.dumps(sys.executable), worktrees=json.dumps(str(root / "worktrees")),
                state=json.dumps(str(root / "dispatcher-state")), events=json.dumps(str(root / "events")),
                profiles="\n".join("{} = {!r}".format(name, name) for name in profile_names),
                args="\n".join("{} = [\"exec\", \"{}\"]".format(name, name) for name in profile_names),
                capabilities=profile_tables,
            ), encoding="utf-8")
            environment = os.environ.copy()
            environment.update({
                "PATH": str(bin_dir) + os.pathsep + environment["PATH"],
                "ISSUE49_GH_STATE": str(state),
                "SFF_AUTOPILOT_PYTHON": sys.executable,
            })
            result = subprocess.run(
                ["bash", str(repository / "automation" / "run_once.sh"), "--config", str(config)],
                cwd=root, env=environment, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
            )
            self.assertNotEqual(result.returncode, 0)
            operations = json.loads(state.read_text(encoding="utf-8"))["operations"]
            self.assertTrue(any("autopilot:blocked" in operation for operation in operations), result.stderr + "\n" + "\n".join(operations))
            self.assertFalse(any("push" in operation or "pr " in operation for operation in operations))


if __name__ == "__main__":
    unittest.main()
