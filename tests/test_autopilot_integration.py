from __future__ import annotations

import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import textwrap
import unittest
from unittest import mock

from automation.dispatcher import Config, Dispatcher
from automation.labels import ALL_LABELS


def git(path: Path, *arguments: str) -> str:
    return subprocess.run(["git", *arguments], cwd=path, check=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.strip()


class DispatcherIntegrationTests(unittest.TestCase):
    def test_fake_gh245_author_reaches_ready_and_fixed_head_audit_handoff(self):
        """Exercise the complete Device-B publication tail through fake gh 2.45."""
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            bare, clone, bin_dir, state = root / "remote.git", root / "clone", root / "bin", root / "fake-state"
            subprocess.run(["git", "init", "--bare", str(bare)], check=True, stdout=subprocess.DEVNULL)
            clone.mkdir(); git(clone, "init", "--initial-branch=main")
            git(clone, "config", "user.name", "fixture"); git(clone, "config", "user.email", "fixture@example.invalid")
            (clone / "README.md").write_text("fixture\n", encoding="utf-8")
            git(clone, "add", "README.md"); git(clone, "commit", "-m", "base")
            git(clone, "remote", "add", "origin", str(bare)); git(clone, "push", "-u", "origin", "main")
            base = git(clone, "rev-parse", "HEAD")
            bin_dir.mkdir(); state.mkdir()
            body = """TASK_ID = SMOKE-001
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = {base}
TARGET_BRANCH = infra/smoke-output
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = automation/smoke-output/**
""".format(base=base)
            issue = {"number": 17, "title": "fake", "body": body, "labels": [{"name": "agent:B-author"}, {"name": "autopilot:queued"}, {"name": "canonical:forbidden"}], "assignees": [{"login": "yuezidd-eng"}], "author": {"login": "ddd99-debug"}, "state": "OPEN", "url": "https://example.invalid/issues/17"}
            (state / "issue.json").write_text(json.dumps(issue), encoding="utf-8")
            (state / "labels.json").write_text(json.dumps(ALL_LABELS), encoding="utf-8")
            fake_gh_source = bin_dir / "fake_gh.py"
            fake_gh_source.write_text(textwrap.dedent("""\
                #!/usr/bin/env python3
                import json, os, subprocess, sys
                from pathlib import Path
                a = sys.argv[1:]
                state = Path(os.environ['FAKE_STATE'])
                def emit(value): print(json.dumps(value))
                with (state / 'invocations.jsonl').open('a', encoding='utf-8') as destination:
                    destination.write(json.dumps(a) + '\\n')
                def pr(head, draft):
                    return {'number': 55, 'url': 'https://example.invalid/pull/55',
                            'isDraft': draft, 'headRefOid': head,
                            'headRefName': 'infra/smoke-output', 'baseRefName': 'main',
                            'author': {'login': 'yuezidd-eng'},
                            'headRepository': {'id': 'R_fake', 'name': 'single-far-field-root'},
                            'headRepositoryOwner': {'id': 'U_fake', 'login': 'ddd99-debug'},
                            'mergeStateStatus': 'CLEAN', 'state': 'OPEN'}
                def require_provenance_fields():
                    fields = set(a[a.index('--json') + 1].split(','))
                    if not {'headRepository', 'headRepositoryOwner'} <= fields:
                        sys.stderr.write('gh 2.45 provenance fields were not requested\\n')
                        raise SystemExit(65)
                if '--slurp' in a:
                    sys.stderr.write('unknown flag: --slurp\\n')
                    raise SystemExit(64)
                if a[:2] == ['api', 'user']:
                    print('yuezidd-eng')
                elif a[:2] == ['api', 'repos/ddd99-debug/single-far-field-root']:
                    print('ddd99-debug/single-far-field-root')
                elif a and a[0] == 'api' and '/requested_reviewers' in a[1]:
                    if '--method' in a:
                        if a[a.index('--method') + 1] != 'POST' or '--input' not in a or a[a.index('--input') + 1] != '-':
                            sys.stderr.write('reviewer mutation did not use POST stdin transport\\n')
                            raise SystemExit(68)
                        payload = json.load(sys.stdin)
                        if payload != {'reviewers': ['ddd99-debug']}:
                            sys.stderr.write('reviewer mutation payload was not bounded JSON\\n')
                            raise SystemExit(69)
                        (state / 'reviewer').write_text('ddd99-debug', encoding='utf-8')
                        emit({'requested_reviewers': [{'login': 'ddd99-debug'}]})
                    else:
                        reviewer = (state / 'reviewer').read_text(encoding='utf-8') if (state / 'reviewer').exists() else ''
                        emit({'users': ([{'login': reviewer}] if reviewer else [])})
                elif a and a[0] == 'api' and any('check-runs' in value for value in a):
                    endpoint = next(value for value in a if 'check-runs' in value)
                    with (state / 'checks.jsonl').open('a', encoding='utf-8') as destination:
                        destination.write(json.dumps(endpoint.split('/commits/', 1)[1].split('/', 1)[0]) + '\\n')
                    emit({'check_runs': [
                        {'name': 'Validate research PR policy', 'status': 'completed', 'conclusion': 'success'},
                        {'name': 'test', 'status': 'completed', 'conclusion': 'success'},
                    ]})
                elif a and a[0] == 'api' and a[1].endswith('/comments?per_page=100') and '--paginate' in a:
                    emit(json.loads((state / 'comments.json').read_text()) if (state / 'comments.json').exists() else [])
                elif a and a[0] == 'api' and '/issues?state=open&' in a[1] and '--paginate' in a:
                    source = json.loads((state / 'issue.json').read_text())
                    source['created_at'] = '2026-09-02T00:00:00Z'
                    source['html_url'] = source['url']
                    source['user'] = source['author']
                    emit([source] if 'agent%3AB-author' in a[1] else [])
                elif a and a[0] == 'api' and a[1].endswith('/issues?state=all&per_page=100') and '--paginate' in a:
                    rows = [json.loads((state / 'issue.json').read_text())]
                    if (state / 'audit.json').exists(): rows.append(json.loads((state / 'audit.json').read_text()))
                    emit(rows)
                elif a and a[0] == 'api' and '--paginate' in a:
                    emit([])
                elif a[:2] == ['label', 'list']:
                    emit([{'name': name} for name in json.loads((state / 'labels.json').read_text())])
                elif a[:2] == ['label', 'create']:
                    labels = json.loads((state / 'labels.json').read_text())
                    if a[2] not in labels:
                        labels.append(a[2])
                        (state / 'labels.json').write_text(json.dumps(labels))
                elif a[:2] == ['issue', 'view']:
                    emit(json.loads((state / ('audit.json' if a[2] == '18' else 'issue.json')).read_text()))
                elif a[:2] == ['issue', 'list']:
                    labels = [a[i + 1] for i, v in enumerate(a[:-1]) if v == '--label']
                    source = json.loads((state / 'issue.json').read_text())
                    source_labels = {item['name'] for item in source['labels']}
                    emit([source] if set(labels) <= source_labels else [])
                elif a[:2] == ['search', 'issues']:
                    emit([])
                elif a[:2] == ['pr', 'list']:
                    require_provenance_fields()
                    if not (state / 'pr-created').exists():
                        emit([])
                    else:
                        head = subprocess.check_output(['git', '--git-dir', os.environ['FAKE_BARE'], 'rev-parse', 'refs/heads/infra/smoke-output'], text=True).strip()
                        emit([pr(head, not (state / 'ready').exists())])
                elif a[:2] == ['pr', 'create']:
                    (state / 'pr-created').write_text('1')
                    print('https://example.invalid/pull/55')
                elif a[:2] == ['pr', 'view']:
                    require_provenance_fields()
                    head = subprocess.check_output(['git', '--git-dir', os.environ['FAKE_BARE'], 'rev-parse', 'refs/heads/infra/smoke-output'], text=True).strip()
                    emit(pr(head, not (state / 'ready').exists()))
                elif a[:2] == ['pr', 'edit']:
                    sys.stderr.write('GraphQL: Projects (classic) is being deprecated (repository.pullRequest.projectCards)\\n')
                    raise SystemExit(66)
                elif a[:2] == ['pr', 'ready']:
                    (state / 'ready').write_text('1', encoding='utf-8')
                elif a[:2] == ['issue', 'create']:
                    body = a[a.index('--body') + 1]
                    (state / 'audit.json').write_text(json.dumps({
                        'number': 18, 'title': a[a.index('--title') + 1], 'body': body,
                        'author': {'login': 'yuezidd-eng'},
                        'assignees': [{'login': 'ddd99-debug'}], 'assignee': 'ddd99-debug',
                        'labels': [{'name': 'agent:A-audit'}, {'name': 'autopilot:queued'}, {'name': 'canonical:forbidden'}],
                        'state': 'OPEN', 'url': 'https://example.invalid/issues/18',
                    }), encoding='utf-8')
                    print('https://example.invalid/issues/18')
                elif a[:2] == ['issue', 'comment']:
                    comments = json.loads((state / 'comments.json').read_text()) if (state / 'comments.json').exists() else []
                    comments.append({'body': a[a.index('--body') + 1], 'user': {'login': 'yuezidd-eng'}})
                    (state / 'comments.json').write_text(json.dumps(comments), encoding='utf-8')
                elif a[:2] == ['issue', 'edit']:
                    item = json.loads((state / 'issue.json').read_text())
                    names = {label['name'] for label in item['labels']}
                    for index, value in enumerate(a[:-1]):
                        if value == '--add-label': names.add(a[index + 1])
                        elif value == '--remove-label': names.discard(a[index + 1])
                    item['labels'] = [{'name': name} for name in sorted(names)]
                    (state / 'issue.json').write_text(json.dumps(item), encoding='utf-8')
                else:
                    sys.stderr.write('unexpected fake gh invocation: ' + ' '.join(a) + '\\n')
                    raise SystemExit(67)
            """), encoding="utf-8")
            fake_codex_source = bin_dir / "fake_codex.py"
            fake_codex_source.write_text(textwrap.dedent("""\
                #!/usr/bin/env python3
                import json, sys
                from pathlib import Path
                a = sys.argv[1:]
                if a == ['--version']:
                    print('codex-cli 0.144.0')
                elif a == ['--help'] or a == ['exec', '--help']:
                    print('exec --model --config <key=value> --sandbox --output-schema --output-last-message')
                elif a and a[0] == 'exec':
                    target = Path.cwd() / 'automation' / 'smoke-output' / 'proof.txt'
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_text('safe smoke output\\n')
                    result = {'verdict': 'SUCCESS', 'summary': 'ok', 'commit_message': 'AUTOPILOT smoke output', 'tests': [], 'pr_title': 'smoke', 'pr_body': 'fixture'}
                    schema = json.loads(Path(a[a.index('--output-schema') + 1]).read_text())
                    if schema['required'] == ['verdict']:
                        result = {'verdict': 'DRY_RUN_OK'}
                    Path(a[a.index('--output-last-message') + 1]).write_text(json.dumps(result))
                else:
                    raise SystemExit(2)
            """), encoding="utf-8")
            if os.name == "nt":
                fake_gh = bin_dir / "gh.cmd"
                fake_codex = bin_dir / "codex.cmd"
                fake_gh.write_text('@"{}" "%~dp0fake_gh.py" %*\r\n'.format(sys.executable), encoding="utf-8")
                fake_codex.write_text('@"{}" "%~dp0fake_codex.py" %*\r\n'.format(sys.executable), encoding="utf-8")
            else:
                fake_gh = bin_dir / "gh"
                fake_codex = bin_dir / "codex"
                fake_gh.write_text(fake_gh_source.read_text(encoding="utf-8"), encoding="utf-8")
                fake_codex.write_text(fake_codex_source.read_text(encoding="utf-8"), encoding="utf-8")
                fake_gh.chmod(fake_gh.stat().st_mode | stat.S_IXUSR)
                fake_codex.chmod(fake_codex.stat().st_mode | stat.S_IXUSR)
            config = root / "config.toml"
            config.write_text(textwrap.dedent("""\
                [autopilot]
                role = "B"
                repository = "ddd99-debug/single-far-field-root"
                clone_path = {clone}
                github_login = "yuezidd-eng"
                gh_binary = {gh}
                codex_binary = {codex}
                worktree_root = {worktrees}
                state_dir = {state_dir}
                event_dir = {events}
                max_jobs_per_cycle = 1
                max_repair_cycles = 2
                max_auto_chain = 3
                planner_enabled = false
                rethlas_enabled = false
                rethlas_command = ["disabled"]
                [autopilot.required_checks]
                MATHEMATICAL = ["Validate research PR policy"]
                INFRASTRUCTURE = ["Validate research PR policy", "test"]

                [profiles]
                math_author = "gpt-5.6-sol"
                math_planner = "gpt-5.6-sol"
                math_audit = "gpt-5.6-sol"
                infra = "gpt-5.6-terra"
                mechanical = "gpt-5.6-luna"

                [profile_args]
                math_author = ["exec", "--model", "gpt-5.6-sol", "--config", 'model_reasoning_effort="xhigh"', "--sandbox", "workspace-write"]
                math_planner = ["exec", "--model", "gpt-5.6-sol", "--config", 'model_reasoning_effort="xhigh"', "--sandbox", "read-only"]
                math_audit = ["exec", "--model", "gpt-5.6-sol", "--config", 'model_reasoning_effort="xhigh"', "--sandbox", "read-only"]
                infra = ["exec", "--model", "gpt-5.6-terra", "--config", 'model_reasoning_effort="xhigh"', "--sandbox", "workspace-write"]
                mechanical = ["exec", "--model", "gpt-5.6-luna", "--config", 'model_reasoning_effort="high"', "--sandbox", "workspace-write"]

                [profile_probes]
                math_author = ["exec", "--model", "gpt-5.6-sol", "--config", 'model_reasoning_effort="xhigh"', "--sandbox", "workspace-write"]
                math_planner = ["exec", "--model", "gpt-5.6-sol", "--config", 'model_reasoning_effort="xhigh"', "--sandbox", "read-only"]
                math_audit = ["exec", "--model", "gpt-5.6-sol", "--config", 'model_reasoning_effort="xhigh"', "--sandbox", "read-only"]
                infra = ["exec", "--model", "gpt-5.6-terra", "--config", 'model_reasoning_effort="xhigh"', "--sandbox", "workspace-write"]
                mechanical = ["exec", "--model", "gpt-5.6-luna", "--config", 'model_reasoning_effort="high"', "--sandbox", "workspace-write"]

                [profile_capabilities.math_author]
                workspace_mode = "workspace-write"
                network_enabled = false
                merge_enabled = false
                [profile_capabilities.math_planner]
                workspace_mode = "read-only"
                network_enabled = false
                merge_enabled = false
                [profile_capabilities.math_audit]
                workspace_mode = "read-only"
                network_enabled = false
                merge_enabled = false
                [profile_capabilities.infra]
                workspace_mode = "workspace-write"
                network_enabled = false
                merge_enabled = false
                [profile_capabilities.mechanical]
                workspace_mode = "workspace-write"
                network_enabled = false
                merge_enabled = false
            """).format(clone=json.dumps(str(clone)), gh=json.dumps(str(fake_gh)), codex=json.dumps(str(fake_codex)), worktrees=json.dumps(str(root / "worktrees")), state_dir=json.dumps(str(root / "state")), events=json.dumps(str(root / "events"))), encoding="utf-8")
            prior = os.environ.copy(); os.environ.update({"FAKE_STATE": str(state), "FAKE_BARE": str(bare), "FAKE_HEAD": base})
            try:
                dispatcher = Dispatcher(Config.from_toml(config))
                with mock.patch("automation.dispatcher.fetch_and_verify"):
                    first_run = dispatcher.run_once()
                    invocation_log = (state / "invocations.jsonl").read_text(encoding="utf-8")
                    self.assertEqual(first_run, 0, invocation_log)
                    self.assertEqual(dispatcher.run_once(), 0)
            finally:
                os.environ.clear(); os.environ.update(prior)
            self.assertTrue((state / "pr-created").exists())
            self.assertEqual((state / "reviewer").read_text(encoding="utf-8"), "ddd99-debug")
            self.assertTrue((state / "ready").exists())
            self.assertTrue((root / "events" / "B-author-17.json").exists())
            self.assertTrue((root / "state" / "ledger-B.json").exists())
            head = git(clone, "rev-parse", "refs/remotes/origin/infra/smoke-output")
            self.assertEqual(git(clone, "show", "refs/remotes/origin/infra/smoke-output:automation/smoke-output/proof.txt"), "safe smoke output")
            audit = json.loads((state / "audit.json").read_text(encoding="utf-8"))
            self.assertEqual(audit["assignee"], "ddd99-debug")
            self.assertIn("agent:A-audit", {label["name"] for label in audit["labels"]})
            self.assertIn("audit-task:17:SMOKE-001:" + head, audit["body"])
            if os.name != "nt":
                self.assertIn("PR_HEAD = " + head, audit["body"])
            invocations = [json.loads(line) for line in (state / "invocations.jsonl").read_text(encoding="utf-8").splitlines()]
            check_heads = [json.loads(line) for line in (state / "checks.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertGreaterEqual(len(check_heads), 2)
            self.assertTrue(all(value == head for value in check_heads))
            created = next(index for index, value in enumerate(invocations) if value[:2] == ["pr", "create"])
            ready = next(index for index, value in enumerate(invocations) if value[:2] == ["pr", "ready"])
            reread = next(index for index, value in enumerate(invocations) if index > ready and value[:2] == ["pr", "view"])
            audit_create = next(index for index, value in enumerate(invocations) if value[:2] == ["issue", "create"])
            check_indices = [index for index, value in enumerate(invocations) if value and value[0] == "api" and any("check-runs" in part for part in value)]
            self.assertLess(created, ready)
            self.assertTrue(any(index < ready for index in check_indices))
            self.assertTrue(any(reread < index < audit_create for index in check_indices))
            self.assertTrue(any(value[:2] == ["issue", "edit"] and "autopilot:review" in value for value in invocations))
            reviewer_endpoint = "repos/ddd99-debug/single-far-field-root/pulls/55/requested_reviewers"
            reviewer_posts = [index for index, value in enumerate(invocations) if value[:2] == ["api", reviewer_endpoint] and "--method" in value]
            self.assertEqual(len(reviewer_posts), 1)
            reviewer_post = invocations[reviewer_posts[0]]
            self.assertEqual(reviewer_post[reviewer_post.index("--input") + 1], "-")
            self.assertTrue(any(index > reviewer_posts[0] and value[:2] == ["api", reviewer_endpoint] and "--method" not in value for index, value in enumerate(invocations)))
            self.assertFalse(any(value[:2] == ["pr", "edit"] for value in invocations))
            self.assertFalse(any(value[:2] == ["pr", "merge"] for value in invocations))


if __name__ == "__main__":
    unittest.main()
