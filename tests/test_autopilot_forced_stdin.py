"""Subprocess regressions for the forced Codex stdin prompt transport."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import stat
import sys
import tempfile
import textwrap
import unittest

from automation.codex_runner import CodexError, CodexRunner, Profile


class ForcedStdinTransportTests(unittest.TestCase):
    def _profile(self, suffix: tuple[str, ...] = ()) -> Profile:
        arguments = (
            "exec", "--model", "gpt-5.6-terra", "--config",
            'model_reasoning_effort="xhigh"', "--sandbox", "workspace-write", *suffix,
        )
        return Profile("infra", "gpt-5.6-terra", arguments, arguments, "workspace-write", False, False)

    def _fake_codex(self, root: Path, *, version: str, structured_mode: str = "schema",
                    mode: str = "success") -> tuple[Path, Path]:
        """Create a fake CLI that rejects implicit stdin and records bytes read.

        Its principal command path deliberately emits the exact real-host error
        unless one final positional ``-`` is present.  Once that contract is
        met, it reads stdin as bytes and records the SHA-256 for assertions.
        """
        script, log = root / "codex.py", root / "codex-exec.jsonl"
        source = textwrap.dedent("""\
            #!/usr/bin/env python3
            import hashlib
            import json
            from pathlib import Path
            import sys

            LOG = Path(__LOG__)
            VERSION = __VERSION__
            STRUCTURED_MODE = __STRUCTURED_MODE__
            MODE = __MODE__
            arguments = sys.argv[1:]

            if arguments == ["--version"]:
                print(VERSION)
            elif arguments == ["--help"]:
                print("exec")
            elif arguments == ["exec", "--help"]:
                if STRUCTURED_MODE == "schema":
                    print("--model --config <key=value> --sandbox --output-schema --output-last-message")
                else:
                    print("--model --config <key=value> --sandbox --json")
            elif arguments and arguments[0] == "exec":
                if arguments[-1:] != ["-"] or arguments.count("-") != 1:
                    print("No prompt provided via stdin.", file=sys.stderr)
                    raise SystemExit(64)
                prompt_bytes = sys.stdin.buffer.read()
                record = {
                    "argv": arguments,
                    "stdin_sha256": hashlib.sha256(prompt_bytes).hexdigest(),
                    "stdin_bytes": len(prompt_bytes),
                }
                with LOG.open("a", encoding="utf-8") as handle:
                    handle.write(json.dumps(record, ensure_ascii=False) + "\\n")
                if MODE == "transport-rejection":
                    print("No prompt provided via stdin.", file=sys.stderr)
                    raise SystemExit(65)
                if not prompt_bytes:
                    print("No prompt provided via stdin.", file=sys.stderr)
                    raise SystemExit(66)
                result = json.dumps({"verdict": "DRY_RUN_OK"})
                if "--output-last-message" in arguments:
                    Path(arguments[arguments.index("--output-last-message") + 1]).write_text(result, encoding="utf-8")
                elif "--json" in arguments:
                    print(result)
                else:
                    raise SystemExit(67)
            else:
                raise SystemExit(2)
        """).replace("__LOG__", repr(str(log))).replace("__VERSION__", repr(version)).replace(
            "__STRUCTURED_MODE__", repr(structured_mode)
        ).replace("__MODE__", repr(mode))
        script.write_text(source, encoding="utf-8")
        if os.name == "nt":
            binary = root / "codex.cmd"
            binary.write_text('@echo off\r\n"{}" "{}" %*\r\n'.format(sys.executable, script), encoding="utf-8")
        else:
            binary = root / "codex"
            binary.write_text(source, encoding="utf-8")
            binary.chmod(binary.stat().st_mode | stat.S_IXUSR)
        return binary, log

    def _runner(self, root: Path, *, version: str, structured_mode: str = "schema",
                mode: str = "success", profile: Profile | None = None) -> tuple[CodexRunner, Path]:
        binary, log = self._fake_codex(root, version=version, structured_mode=structured_mode, mode=mode)
        return CodexRunner(str(binary), {"infra": profile or self._profile()}, root / "events"), log

    @staticmethod
    def _schema() -> dict[str, object]:
        return {
            "type": "object", "additionalProperties": False, "required": ["verdict"],
            "properties": {"verdict": {"type": "string", "enum": ["DRY_RUN_OK"]}},
        }

    @staticmethod
    def _records(log: Path) -> list[dict[str, object]]:
        return [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]

    def _assert_forced_stdin(self, record: dict[str, object], prompt: str) -> None:
        arguments = record["argv"]
        self.assertIsInstance(arguments, list)
        self.assertEqual(arguments[-1], "-")
        self.assertEqual(arguments.count("-"), 1)
        self.assertNotIn(prompt, arguments)
        self.assertEqual(record["stdin_sha256"], hashlib.sha256(prompt.encode("utf-8")).hexdigest())
        self.assertEqual(record["stdin_bytes"], len(prompt.encode("utf-8")))

    def test_codex_0149_requires_dash_sentinel_and_preserves_multiline_unicode_prompt(self):
        with tempfile.TemporaryDirectory() as temporary:
            prompt = "-leading dash is data\\nmultiline unicode: 雪 ☃\nlast line"
            runner, log = self._runner(Path(temporary), version="codex-cli 0.149.1")
            self.assertEqual(runner.run(prompt, self._schema(), "infra", "codex-0149"), {"verdict": "DRY_RUN_OK"})
            records = self._records(log)
            self.assertGreaterEqual(len(records), 2)  # dry run plus normal invocation
            self._assert_forced_stdin(records[-1], prompt)
            self.assertIn("--output-schema", records[-1]["argv"])
            self.assertIn("--output-last-message", records[-1]["argv"])

    def test_codex_0152_accepts_dash_sentinel(self):
        with tempfile.TemporaryDirectory() as temporary:
            prompt = "Codex 0.152 still receives this through forced stdin."
            runner, log = self._runner(Path(temporary), version="codex-cli 0.152.0")
            self.assertEqual(runner.run(prompt, self._schema(), "infra", "codex-0152"), {"verdict": "DRY_RUN_OK"})
            self._assert_forced_stdin(self._records(log)[-1], prompt)

    def test_json_stdout_forces_stdin(self):
        with tempfile.TemporaryDirectory() as temporary:
            prompt = "json stdout prompt"
            runner, log = self._runner(Path(temporary), version="codex-cli 0.152.0", structured_mode="json")
            self.assertEqual(runner.run(prompt, self._schema(), "infra", "json-stdout"), {"verdict": "DRY_RUN_OK"})
            record = self._records(log)[-1]
            self._assert_forced_stdin(record, prompt)
            self.assertIn("--json", record["argv"])

    def test_schema_validated_result_is_checkpointed_before_runner_returns(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            runner, _log = self._runner(root, version="codex-cli 0.152.0")
            observed: list[dict[str, object]] = []

            def checkpoint(value: dict[str, object]) -> None:
                self.assertFalse((root / "events" / "checkpoint-order.json").exists())
                observed.append(value)

            result = runner.run(
                "checkpoint before return", self._schema(), "infra",
                "checkpoint-order", result_callback=checkpoint,
            )
            self.assertEqual(observed, [result])
            self.assertTrue((root / "events" / "checkpoint-order.json").exists())

    def test_empty_prompt_fails_closed_without_starting_the_cli(self):
        with tempfile.TemporaryDirectory() as temporary:
            runner, log = self._runner(Path(temporary), version="codex-cli 0.149.1")
            with self.assertRaisesRegex(CodexError, "prompt is invalid"):
                runner.run("", self._schema(), "infra", "empty-prompt")
            self.assertFalse(log.exists())

    def test_duplicate_sentinel_and_positional_profile_prompts_are_rejected(self):
        for suffix in (("-",), ("forged positional prompt",)):
            with self.subTest(suffix=suffix), tempfile.TemporaryDirectory() as temporary:
                runner, log = self._runner(
                    Path(temporary), version="codex-cli 0.149.1", profile=self._profile(suffix)
                )
                with self.assertRaisesRegex(CodexError, "stdin sentinel|positional prompt"):
                    runner.run("safe prompt", self._schema(), "infra", "bad-profile")
                self.assertFalse(log.exists())

    def test_empty_stdin_error_is_classified_as_prompt_transport_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            runner, log = self._runner(
                Path(temporary), version="codex-cli 0.149.1", mode="transport-rejection"
            )
            with self.assertRaisesRegex(CodexError, "PROMPT_TRANSPORT_REJECTED"):
                runner.run("transport classification", self._schema(), "infra", "transport-error")
            self.assertEqual(self._records(log)[-1]["argv"][-1], "-")

    def test_timer_remains_disabled_without_explicit_enable(self):
        root = Path(__file__).resolve().parents[1]
        for name in ("install_device_a.sh", "install_device_b.sh"):
            installer = (root / "automation" / name).read_text(encoding="utf-8")
            enable_guard = 'if [ "$enable" -eq 1 ]; then'
            self.assertIn(enable_guard, installer)
            self.assertNotIn("enable --now sff-autopilot", installer[:installer.index(enable_guard)])


if __name__ == "__main__":
    unittest.main()
