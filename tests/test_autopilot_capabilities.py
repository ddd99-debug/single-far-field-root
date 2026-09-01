import io
from contextlib import redirect_stderr
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest

from automation.bootstrap import bootstrap, main as bootstrap_main
from automation.codex_runner import CodexError, is_sign_in_failure
from automation.dispatcher import Config


class CodexCapabilityRepairTests(unittest.TestCase):
    def _repo(self, root: Path) -> Path:
        repo = root / "repo"
        subprocess.run(["git", "init", "--initial-branch=main", str(repo)], check=True, stdout=subprocess.DEVNULL)
        return repo

    def _fake_codex(self, root: Path, config_help: str, mode: str = "success",
                    version: str = "codex-cli 0.144.0") -> tuple[Path, Path]:
        script, log, signed_in = root / "codex.py", root / "codex.log", root / "signed-in"
        exec_help = "--model {} --sandbox --output-schema --output-last-message".format(config_help)
        script.write_text("""#!/usr/bin/env python3
import json
from pathlib import Path
import sys

a = sys.argv[1:]
log = Path({log!r})
signed_in = Path({signed_in!r})
log.open('a', encoding='utf-8').write(' '.join(a) + '\\n')
if a == ['--version']:
    print({version!r})
elif a == ['--help']:
    print('exec')
elif a == ['exec', '--help']:
    print({exec_help!r})
elif a == ['login'] and {mode!r} == 'sign-in-then-login':
    signed_in.write_text('ok', encoding='utf-8')
elif a and a[0] == 'exec':
    override = next((a[index + 1] for index, item in enumerate(a[:-1]) if item in ('--config', '-c')), '')
    model = a[a.index('--model') + 1] if '--model' in a else ''
    if {mode!r} == 'reject-key' and override.startswith('model_reasoning_effort='):
        print('unknown configuration key: model_reasoning_effort', file=sys.stderr)
        raise SystemExit(31)
    if {mode!r} == 'reject-value' and override.endswith('"xhigh"'):
        print('invalid model_reasoning_effort value', file=sys.stderr)
        raise SystemExit(32)
    if {mode!r} == 'terra-model-error' and model == 'gpt-5.6-terra':
        print('signed in as example; model gpt-5.6-terra is not available for this account', file=sys.stderr)
        raise SystemExit(35)
    if {mode!r} == 'luna-model-error' and model == 'gpt-5.6-luna':
        print('signed in as example; model gpt-5.6-luna is not available for this account', file=sys.stderr)
        raise SystemExit(36)
    if {mode!r} == 'signed-out':
        print('not signed in to ChatGPT', file=sys.stderr)
        raise SystemExit(33)
    if {mode!r} == 'sign-in-then-login' and not signed_in.exists():
        print('not signed in to ChatGPT', file=sys.stderr)
        raise SystemExit(34)
    Path(a[a.index('--output-last-message') + 1]).write_text(json.dumps({{'verdict': 'DRY_RUN_OK'}}), encoding='utf-8')
else:
    raise SystemExit(2)
""".format(log=str(log), signed_in=str(signed_in), exec_help=exec_help, mode=mode, version=version), encoding="utf-8")
        if os.name == "nt":
            binary = root / "codex.cmd"
            binary.write_text('@echo off\r\n"{}" "{}" %*\r\n'.format(sys.executable, script), encoding="utf-8")
        else:
            binary = root / "codex"
            binary.write_text(script.read_text(encoding="utf-8"), encoding="utf-8")
            binary.chmod(binary.stat().st_mode | stat.S_IXUSR)
        return binary, log

    def _bootstrap(self, root: Path, config_help: str, mode: str = "success", role: str = "A",
                   version: str = "codex-cli 0.144.0") -> tuple[Path, Path]:
        repo = self._repo(root)
        binary, log = self._fake_codex(root, config_help, mode, version)
        config = bootstrap(repo, role, "ddd99-debug" if role == "A" else "yuezidd-eng", str(binary), root / "config", root / "state")
        return config, log

    def test_generic_config_flag_without_key_name_reaches_real_dry_run(self):
        with tempfile.TemporaryDirectory() as temporary:
            config, log = self._bootstrap(Path(temporary), "--config <key=value>")
            self.assertTrue(config.exists())
            calls = log.read_text(encoding="utf-8")
            self.assertIn("exec --model gpt-5.6-sol", calls)
            self.assertIn('model_reasoning_effort="xhigh"', calls)

    def test_long_config_flag_is_selected(self):
        with tempfile.TemporaryDirectory() as temporary:
            config, _ = self._bootstrap(Path(temporary), "--config <key=value>")
            profile = Config.from_toml(config).profiles["math_audit"]
            self.assertIn("--config", profile.arguments)
            self.assertNotIn("-c", profile.arguments)

    def test_short_config_flag_is_selected_when_only_short_is_advertised(self):
        with tempfile.TemporaryDirectory() as temporary:
            config, _ = self._bootstrap(Path(temporary), "-c <key=value>")
            profile = Config.from_toml(config).profiles["math_audit"]
            self.assertIn("-c", profile.arguments)
            self.assertNotIn("--config", profile.arguments)

    def test_missing_generic_config_flag_fails_closed(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repo = self._repo(root)
            binary, _ = self._fake_codex(root, "--config <path>")
            with self.assertRaisesRegex(CodexError, "generic --config/-c key=value"):
                bootstrap(repo, "A", "ddd99-debug", str(binary), root / "config", root / "state")

    def test_real_dry_run_rejected_reasoning_key_fails_closed(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repo = self._repo(root)
            binary, log = self._fake_codex(root, "--config <key=value>", "reject-key")
            with self.assertRaisesRegex(CodexError, "dry run failed"):
                bootstrap(repo, "A", "ddd99-debug", str(binary), root / "config", root / "state")
            self.assertIn('model_reasoning_effort="xhigh"', log.read_text(encoding="utf-8"))

    def test_real_dry_run_rejected_reasoning_value_fails_closed(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repo = self._repo(root)
            binary, log = self._fake_codex(root, "--config <key=value>", "reject-value")
            with self.assertRaisesRegex(CodexError, "dry run failed"):
                bootstrap(repo, "A", "ddd99-debug", str(binary), root / "config", root / "state")
            self.assertIn('model_reasoning_effort="xhigh"', log.read_text(encoding="utf-8"))

    def test_exact_reasoning_override_is_preserved_for_every_generated_profile(self):
        expected = {"math_author": "xhigh", "math_planner": "xhigh", "infra": "xhigh", "mechanical": "high"}
        with tempfile.TemporaryDirectory() as temporary:
            config, _ = self._bootstrap(Path(temporary), "--config <key=value>", role="B")
            profiles = Config.from_toml(config).profiles
            for name, reasoning in expected.items():
                with self.subTest(profile=name):
                    self.assertIn('model_reasoning_effort="{}"'.format(reasoning), profiles[name].arguments)

    def test_interactive_login_is_limited_to_real_sign_in_failure(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repo = self._repo(root)
            binary, log = self._fake_codex(root, "--config <path>")
            stderr = io.StringIO()
            with redirect_stderr(stderr):
                status = bootstrap_main([
                    "--repo", str(repo), "--role", "A", "--login", "ddd99-debug",
                    "--codex-binary", str(binary), "--config-dir", str(root / "config"),
                    "--state-dir", str(root / "state"), "--interactive",
                ])
            self.assertEqual(status, 2)
            self.assertNotIn("login", log.read_text(encoding="utf-8"))
            self.assertNotIn(" --interactive", stderr.getvalue())
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repo = self._repo(root)
            binary, log = self._fake_codex(root, "--config <key=value>", "sign-in-then-login")
            status = bootstrap_main([
                "--repo", str(repo), "--role", "A", "--login", "ddd99-debug",
                "--codex-binary", str(binary), "--config-dir", str(root / "config"),
                "--state-dir", str(root / "state"), "--interactive",
            ])
            self.assertEqual(status, 0)
            calls = log.read_text(encoding="utf-8").splitlines()
            self.assertIn("login", calls)
            first_dry_run = next(index for index, call in enumerate(calls) if call.startswith("exec --model gpt-5.6-sol"))
            self.assertGreater(calls.index("login"), first_dry_run)

    def test_codex_0135_rejected_before_profile_run(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repo = self._repo(root)
            binary, log = self._fake_codex(root, "--config <key=value>", version="codex-cli 0.135.0")
            with self.assertRaisesRegex(CodexError, "codex --upgrade"):
                bootstrap(repo, "A", "ddd99-debug", str(binary), root / "config", root / "state")
            self.assertNotIn("exec --model", log.read_text(encoding="utf-8"))

    def test_codex_0144_accepted_for_profile_run(self):
        with tempfile.TemporaryDirectory() as temporary:
            config, log = self._bootstrap(Path(temporary), "--config <key=value>", version="codex-cli 0.144.0")
            self.assertTrue(config.exists())
            self.assertIn("exec --model gpt-5.6-sol", log.read_text(encoding="utf-8"))

    def test_codex_newer_accepted(self):
        with tempfile.TemporaryDirectory() as temporary:
            config, _ = self._bootstrap(Path(temporary), "--config <key=value>", version="codex-cli 0.145.1")
            self.assertTrue(config.exists())

    def test_malformed_version_fails_closed(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repo = self._repo(root)
            binary, log = self._fake_codex(root, "--config <key=value>", version="codex-cli development build")
            with self.assertRaisesRegex(CodexError, "parseable semantic version"):
                bootstrap(repo, "A", "ddd99-debug", str(binary), root / "config", root / "state")
            self.assertNotIn("exec --model", log.read_text(encoding="utf-8"))

    def test_sol_xhigh_exact_override(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            a_config, _ = self._bootstrap(root, "--config <key=value>", role="A")
            self.assertIn('model_reasoning_effort="xhigh"', Config.from_toml(a_config).profiles["math_audit"].arguments)

    def test_no_sol_max_in_generated_config(self):
        with tempfile.TemporaryDirectory() as temporary:
            config, _ = self._bootstrap(Path(temporary), "--config <key=value>", role="B")
            generated = config.read_text(encoding="utf-8")
            self.assertNotIn('model_reasoning_effort="max"', generated)
            self.assertNotRegex(generated, r"gpt-5\.6-sol[^\n]*max")

    def test_terra_luna_model_errors_not_misclassified_as_sign_out(self):
        for mode in ("terra-model-error", "luna-model-error"):
            with self.subTest(mode=mode), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                repo = self._repo(root)
                binary, log = self._fake_codex(root, "--config <key=value>", mode)
                stderr = io.StringIO()
                with redirect_stderr(stderr):
                    status = bootstrap_main([
                        "--repo", str(repo), "--role", "B", "--login", "yuezidd-eng",
                        "--codex-binary", str(binary), "--config-dir", str(root / "config"),
                        "--state-dir", str(root / "state"), "--interactive",
                    ])
                self.assertEqual(status, 2)
                self.assertIn("model entitlement", stderr.getvalue())
                self.assertNotIn("login", log.read_text(encoding="utf-8").splitlines())
                self.assertFalse(is_sign_in_failure(CodexError(stderr.getvalue())))

    def test_upgrade_remediation_is_single_and_exact(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            repo = self._repo(root)
            binary, _ = self._fake_codex(root, "--config <key=value>", version="codex-cli 0.135.0")
            stderr = io.StringIO()
            with redirect_stderr(stderr):
                status = bootstrap_main([
                    "--repo", str(repo), "--role", "A", "--login", "ddd99-debug",
                    "--codex-binary", str(binary), "--config-dir", str(root / "config"),
                    "--state-dir", str(root / "state"),
                ])
            self.assertEqual(status, 2)
            self.assertEqual(stderr.getvalue().count("codex --upgrade"), 1)
            self.assertIn("Run exactly: codex --upgrade", stderr.getvalue())
            self.assertNotIn("-m automation.bootstrap", stderr.getvalue())

    def test_timer_remains_disabled_without_enable_flag(self):
        root = Path(__file__).resolve().parents[1]
        for name in ("install_device_a.sh", "install_device_b.sh"):
            installer = (root / "automation" / name).read_text(encoding="utf-8")
            enable_guard = 'if [ "$enable" -eq 1 ]; then'
            self.assertIn(enable_guard, installer)
            self.assertNotIn("enable --now sff-autopilot", installer[:installer.index(enable_guard)])


if __name__ == "__main__":
    unittest.main()
