from __future__ import annotations

import json
import os
from pathlib import Path
import stat
import sys
import tempfile
import textwrap
import unittest
from unittest import mock

from automation.codex_runner import Profile
from automation.dispatcher import Config, Dispatcher, _completion_marker
from automation.github_cli import GitHubCLI, GitHubError
from automation.task_parser import parse_task


REPOSITORY = "ddd99-debug/single-far-field-root"


class FakeGh245:
    """A subprocess-only gh 2.45 surface that rejects the newer --slurp flag."""

    def __init__(self, root: Path):
        self.state = root / "gh-state"
        self.state.mkdir()
        script = root / "fake_gh.py"
        script.write_text(textwrap.dedent("""\
            #!/usr/bin/env python3
            import json
            import os
            from pathlib import Path
            import sys

            arguments = sys.argv[1:]
            state = Path(os.environ["GH245_FAKE_STATE"])
            with (state / "invocations.jsonl").open("a", encoding="utf-8") as destination:
                destination.write(json.dumps(arguments) + "\\n")

            if "--slurp" in arguments:
                sys.stderr.write("unknown flag: --slurp\\n")
                raise SystemExit(64)

            def emit(value):
                sys.stdout.write(json.dumps(value))

            if arguments == ["--version"]:
                print("gh version 2.45.0")
            elif arguments == ["api", "--help"]:
                print("Usage: gh api <endpoint> [flags]\\n  --paginate")
            elif arguments and arguments[0] == "api":
                endpoint = next((value for value in arguments if value.startswith("repos/")), "")
                if "/issues/" in endpoint and "/comments" in endpoint:
                    dynamic = state / "comments.json"
                    if dynamic.exists():
                        emit(json.loads(dynamic.read_text(encoding="utf-8")))
                    else:
                        sys.stdout.write((state / "comments.raw").read_text(encoding="utf-8"))
                elif "/pulls/" in endpoint and "/reviews" in endpoint:
                    sys.stdout.write((state / "reviews.raw").read_text(encoding="utf-8"))
                elif "/pulls?state=closed" in endpoint:
                    emit([{
                        "number": 245, "merged_at": "2026-09-02T00:00:00Z",
                        "merge_commit_sha": "b" * 40, "draft": False,
                        "body": "fixture", "user": {"login": "yuezidd-eng"},
                        "head": {
                            "sha": "a" * 40, "ref": "infra/gh245-provenance",
                            "repo": {"id": "R_fake", "name": "single-far-field-root",
                                     "full_name": "ddd99-debug/single-far-field-root",
                                     "owner": {"login": "ddd99-debug"}},
                        },
                        "base": {
                            "ref": "main",
                            "repo": {"full_name": "ddd99-debug/single-far-field-root"},
                        },
                        "labels": [],
                    }])
                else:
                    sys.stderr.write("unexpected api endpoint\\n")
                    raise SystemExit(2)
            elif arguments[:2] == ["issue", "comment"]:
                body = arguments[arguments.index("--body") + 1]
                comments_path = state / "comments.json"
                comments = json.loads(comments_path.read_text(encoding="utf-8"))
                comments.append({"id": len(comments) + 1, "body": body,
                                 "user": {"login": "yuezidd-eng"}})
                comments_path.write_text(json.dumps(comments), encoding="utf-8")
            elif arguments[:2] == ["issue", "edit"]:
                pass
            elif arguments[:2] == ["pr", "list"]:
                emit([{
                    "number": 245, "headRefOid": "a" * 40,
                    "headRepository": {"id": "R_fake", "name": "single-far-field-root"},
                    "headRepositoryOwner": {"id": "U_fake", "login": "ddd99-debug"},
                }])
            elif arguments[:2] == ["pr", "view"]:
                emit({
                    "number": 245, "headRefOid": "a" * 40,
                    "headRepository": {"id": "R_fake", "name": "single-far-field-root"},
                    "headRepositoryOwner": {"id": "U_fake", "login": "ddd99-debug"},
                })
            else:
                sys.stderr.write("unexpected fake gh invocation\\n")
                raise SystemExit(2)
        """), encoding="utf-8")
        if os.name == "nt":
            self.binary = root / "fake-gh.cmd"
            self.binary.write_text('@"{}" "%~dp0fake_gh.py" %*\r\n'.format(sys.executable), encoding="utf-8")
        else:
            self.binary = root / "fake-gh"
            self.binary.write_text(script.read_text(encoding="utf-8"), encoding="utf-8")
            self.binary.chmod(self.binary.stat().st_mode | stat.S_IXUSR)

    def raw(self, kind: str, value: str) -> None:
        (self.state / (kind + ".raw")).write_text(value, encoding="utf-8")

    def dynamic_comments(self) -> None:
        (self.state / "comments.json").write_text("[]", encoding="utf-8")

    def invocations(self) -> list[list[str]]:
        log = self.state / "invocations.jsonl"
        if not log.exists():
            return []
        return [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]


class GitHub245PaginationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.fake = FakeGh245(self.root)
        self.environment = mock.patch.dict(os.environ, {"GH245_FAKE_STATE": str(self.fake.state)})
        self.environment.start()
        self.github = GitHubCLI(str(self.fake.binary), REPOSITORY)

    def tearDown(self) -> None:
        self.environment.stop()
        self.temporary.cleanup()

    def _dispatcher(self) -> Dispatcher:
        profiles = {
            name: Profile(name, name, ("exec", name), ("exec", name), "workspace-write", False, False)
            for name in ("math_author", "math_planner", "infra", "mechanical")
        }
        config = Config(
            "B", REPOSITORY, self.root / "clone", "yuezidd-eng", str(self.fake.binary), "codex",
            self.root / "worktrees", self.root / "state", self.root / "events", 1, 2, 3,
            False, False, ["disabled"], profiles, {},
            {"MATHEMATICAL": ("Validate research PR policy",),
             "INFRASTRUCTURE": ("Validate research PR policy", "test")},
        )
        return Dispatcher(config)

    def test_gh_245_help_without_slurp_accepted_and_runtime_has_no_slurp(self):
        self.fake.raw("comments", "[]")
        self.assertIn("--paginate", self.github.run("api", "--help"))
        self.assertEqual(self.github.issue_comments(46), [])
        self.assertTrue(all("--slurp" not in arguments for arguments in self.fake.invocations()))

    def test_pr_readers_request_head_repository_owner_on_gh245(self):
        by_branch = self.github.pull_by_branch("infra/gh245-provenance")
        viewed = self.github.pull(245)
        merged = self.github.merged_pull_requests()
        self.assertEqual(by_branch["headRepositoryOwner"]["login"], "ddd99-debug")
        self.assertEqual(viewed["headRepository"]["name"], "single-far-field-root")
        self.assertEqual(merged[0]["headRepository"]["nameWithOwner"], REPOSITORY)
        readers = [arguments for arguments in self.fake.invocations() if arguments[:2] in (["pr", "list"], ["pr", "view"])]
        self.assertEqual(len(readers), 2)
        for arguments in readers:
            fields = set(arguments[arguments.index("--json") + 1].split(","))
            self.assertTrue({"headRepository", "headRepositoryOwner"} <= fields)
        self.assertTrue(any(
            arguments and arguments[0] == "api" and "/pulls?state=closed" in arguments[1]
            and "--paginate" in arguments
            for arguments in self.fake.invocations()
        ))

    def test_canonical_head_repository_identity_accepts_new_and_gh245_shapes(self):
        dispatcher = self._dispatcher()
        self.assertTrue(dispatcher._same_repository({
            "headRepository": {"id": "R_full", "nameWithOwner": REPOSITORY},
        }))
        self.assertTrue(dispatcher._same_repository({
            "headRepository": {"id": "R_fake", "name": "single-far-field-root"},
            "headRepositoryOwner": {"id": "U_fake", "login": "ddd99-debug"},
        }))

    def test_canonical_head_repository_identity_rejects_adversarial_shapes(self):
        dispatcher = self._dispatcher()
        matching_author = {"author": {"login": "yuezidd-eng"}}
        invalid = {
            "same-name-different-owner": {
                "headRepository": {"name": "single-far-field-root"},
                "headRepositoryOwner": {"login": "fork-owner"},
            },
            "same-owner-different-name": {
                "headRepository": {"name": "different-repository"},
                "headRepositoryOwner": {"login": "ddd99-debug"},
            },
            "missing-owner": {"headRepository": {"name": "single-far-field-root"}},
            "deleted-head-repository": {"headRepository": None},
            "malformed-head-repository": {"headRepository": []},
            "contradictory-name-with-owner": {
                "headRepository": {"nameWithOwner": "other-owner/single-far-field-root", "name": "single-far-field-root"},
                "headRepositoryOwner": {"login": "ddd99-debug"},
            },
            "contradictory-full-fallback": {
                "headRepository": {"nameWithOwner": REPOSITORY, "name": "different-repository"},
                "headRepositoryOwner": {"login": "ddd99-debug"},
            },
            "fork-with-same-name": {
                "headRepository": {"id": "independently-untrusted", "name": "single-far-field-root"},
                "headRepositoryOwner": {"login": "fork-owner"},
            },
            "author-identity-alone": matching_author,
        }
        for name, pr in invalid.items():
            with self.subTest(name=name):
                self.assertFalse(dispatcher._same_repository(pr))

    def test_single_page_comments(self):
        self.fake.raw("comments", '[{"id": 1, "body": "first", "user": {"login": "ddd99-debug"}}]')
        self.assertEqual([comment["id"] for comment in self.github.issue_comments(46)], [1])

    def test_multipage_concatenated_comment_arrays_preserve_server_order(self):
        self.fake.raw("comments", textwrap.dedent("""\
            [
              {"id": 1, "body": "first", "created_at": "2026-01-01T00:00:00Z"}
            ]
            [
              {"id": 2, "body": "second", "created_at": "2026-01-01T00:01:00Z"},
              {"id": 3, "body": "third", "created_at": "2026-01-01T00:02:00Z"}
            ]
        """))
        comments = self.github.issue_comments(46)
        self.assertEqual([comment["id"] for comment in comments], [1, 2, 3])
        self.assertEqual([comment["created_at"] for comment in comments], [
            "2026-01-01T00:00:00Z", "2026-01-01T00:01:00Z", "2026-01-01T00:02:00Z",
        ])

    def test_multipage_concatenated_review_arrays_preserve_server_order(self):
        self.fake.raw("reviews", '[{"id": 4, "state": "APPROVED", "commit_id": "a", "submitted_at": "2026-01-01T00:00:00Z"}][{"id": 5, "state": "CHANGES_REQUESTED", "commit_id": "b", "submitted_at": "2026-01-01T00:01:00Z"}]')
        self.assertEqual(
            [(review["id"], review["state"], review["commit_id"], review["submitted_at"])
             for review in self.github.pull_reviews(47)],
            [(4, "APPROVED", "a", "2026-01-01T00:00:00Z"),
             (5, "CHANGES_REQUESTED", "b", "2026-01-01T00:01:00Z")],
        )

    def test_marker_issue_reader_includes_closed_filters_prs_and_refreshes_objects(self):
        marker = "<!-- sff-autopilot:canonical-marker -->"
        summaries = [
            {"number": 71, "body": marker, "state": "closed"},
            {"number": 72, "body": marker, "pull_request": {"url": "ignored"}},
            {"number": 73, "body": "unrelated"},
        ]
        canonical = {
            "number": 71, "title": "canonical", "body": marker,
            "state": "CLOSED", "author": {"login": "yuezidd-eng"},
        }
        with mock.patch.object(
            self.github, "paginated_api_arrays", return_value=summaries,
        ) as pages, mock.patch.object(
            self.github, "issue", return_value=canonical,
        ) as issue:
            self.assertEqual(self.github.issues_with_marker(marker), [canonical])
        pages.assert_called_once_with(
            "repos/{}/issues?state=all&per_page=100".format(REPOSITORY),
        )
        issue.assert_called_once_with(71)

        with mock.patch.object(self.github, "paginated_api_arrays", return_value=[
            {"number": 71, "body": marker}, {"number": 71, "body": marker},
        ]), self.assertRaisesRegex(GitHubError, "duplicate number"):
            self.github.issues_with_marker(marker)

    def test_empty_page_stream(self):
        self.fake.raw("comments", " \n\t ")
        self.assertEqual(self.github.issue_comments(46), [])

    def test_malformed_second_page_fails_closed(self):
        self.fake.raw("comments", '[{"id": 1}]\n[{"id":')
        with self.assertRaisesRegex(GitHubError, "malformed paginated JSON"):
            self.github.issue_comments(46)

    def test_nonarray_page_fails_closed(self):
        self.fake.raw("comments", '{"id": 1}')
        with self.assertRaisesRegex(GitHubError, "was not an array"):
            self.github.issue_comments(46)

    def test_trailing_garbage_fails_closed(self):
        self.fake.raw("comments", '[{"id": 1}] trailing')
        with self.assertRaisesRegex(GitHubError, "malformed paginated JSON"):
            self.github.issue_comments(46)

    def test_oversized_output_fails_closed(self):
        self.fake.raw("comments", "[] [] [] []")
        with mock.patch("automation.github_cli.MAX_PAGINATED_JSON_BYTES", 8):
            with self.assertRaisesRegex(GitHubError, "exceeded the safe limit"):
                self.github.issue_comments(46)

    def test_claim_and_block_comments_work_on_gh245(self):
        self.fake.dynamic_comments()
        dispatcher = self._dispatcher()
        task = parse_task("""TASK_ID = INFRA-245
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
TARGET_BRANCH = infra/gh245-pagination
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = automation/**
""")
        issue = {"number": 245, "labels": [{"name": "autopilot:queued"}]}
        dispatcher._claim(issue, task, "B-author")
        dispatcher._block(issue, task, "B-author", "fixture failure")

        comments = json.loads((self.fake.state / "comments.json").read_text(encoding="utf-8"))
        self.assertEqual(len(comments), 2)
        self.assertIn(_completion_marker("claim", 245, task), comments[0]["body"])
        self.assertIn(_completion_marker("blocked", 245, task), comments[1]["body"])
        self.assertTrue(all("--slurp" not in arguments for arguments in self.fake.invocations()))


if __name__ == "__main__":
    unittest.main()
