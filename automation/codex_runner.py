"""Noninteractive Codex adapter with capability probing and redacted events."""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import re
import subprocess
import time
from typing import Any, Mapping


class CodexError(RuntimeError):
    pass


_SECRET = re.compile(r"(?i)(api[_-]?key|token|password|authorization|bearer)\s*([=:])\s*(?:bearer\s+)?[^\s,;]+")


def redact(value: str) -> str:
    """Keep useful failure context while removing credential-like values."""
    return _SECRET.sub(lambda match: match.group(1) + match.group(2) + "[REDACTED]", value)


@dataclass(frozen=True)
class Capability:
    version: str
    help_text: str
    supports_exec: bool
    supports_model_option: bool


class CodexRunner:
    """The exact CLI arguments come only from local configuration.

    The dispatcher never guesses a model flag or writes an API key.  The
    configured invocation must emit one JSON object matching the requested
    local schema.  Prompt text goes to standard input, not a shell command.
    """

    def __init__(self, binary: str, configured_args: list[str], event_dir: Path, timeout_seconds: int = 1800):
        self.binary = binary
        self.configured_args = list(configured_args)
        self.event_dir = event_dir
        self.timeout_seconds = timeout_seconds
        if any(not isinstance(item, str) or "\x00" in item for item in self.configured_args):
            raise CodexError("configured Codex arguments are not safe strings")

    def _run(self, arguments: list[str], stdin: str | None = None, timeout: int = 30, cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
        try:
            return subprocess.run([self.binary, *arguments], input=stdin, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout, check=False, cwd=cwd)
        except (OSError, subprocess.TimeoutExpired) as error:
            raise CodexError("Codex command did not complete") from error

    def detect(self) -> Capability:
        version = self._run(["--version"])
        help_result = self._run(["--help"])
        if version.returncode or help_result.returncode:
            raise CodexError("unable to inspect installed Codex CLI")
        text = help_result.stdout + "\n" + help_result.stderr
        return Capability(
            version=redact(version.stdout.strip())[:500], help_text=redact(text)[:20_000],
            supports_exec=re.search(r"(?m)^\s*exec\b", text) is not None,
            supports_model_option="--model" in text,
        )

    def validate_profile(self, requested_profile: str) -> Capability:
        capability = self.detect()
        if not self.configured_args:
            raise CodexError("CHECKPOINT: configure codex_noninteractive_args after inspecting local Codex help")
        if requested_profile and not capability.supports_model_option and "--model" not in self.configured_args:
            raise CodexError("CHECKPOINT: installed Codex help does not expose the configured model-selection mechanism")
        return capability

    def _event(self, name: str, value: Mapping[str, Any]) -> None:
        self.event_dir.mkdir(parents=True, exist_ok=True)
        # Events contain only fixed summaries and schema-validated final data;
        # raw assistant output is intentionally never persisted.
        (self.event_dir / name).write_text(json.dumps(value, sort_keys=True, indent=2) + "\n", encoding="utf-8")

    def run(self, prompt: str, schema: Mapping[str, Any], profile: str, event_key: str, cwd: Path | None = None) -> dict[str, Any]:
        if not isinstance(prompt, str) or len(prompt) > 500_000:
            raise CodexError("prompt is invalid")
        self.validate_profile(profile)
        began = time.monotonic()
        result = self._run(self.configured_args, stdin=prompt, timeout=self.timeout_seconds, cwd=cwd)
        digest = hashlib.sha256(result.stdout.encode("utf-8", "replace")).hexdigest()
        event = {
            "event_key": event_key, "exit_code": result.returncode,
            "elapsed_seconds": round(time.monotonic() - began, 3),
            "stdout_sha256": digest,
            "stderr_summary": redact(result.stderr.strip())[:500],
        }
        if result.returncode:
            self._event(event_key + ".json", event)
            raise CodexError("Codex returned a non-zero exit status")
        try:
            value = json.loads(result.stdout)
        except json.JSONDecodeError as error:
            self._event(event_key + ".json", event)
            raise CodexError("Codex did not emit one structured JSON result") from error
        if not isinstance(value, dict):
            self._event(event_key + ".json", event)
            raise CodexError("Codex result must be a JSON object")
        validate_schema(value, schema)
        event["result"] = value
        self._event(event_key + ".json", event)
        return value


def validate_schema(value: Any, schema: Mapping[str, Any]) -> None:
    """A compact dependency-free JSON-schema subset for our result artifacts."""
    if schema.get("type") != "object" or not isinstance(value, dict):
        raise CodexError("result schema must be an object")
    required = schema.get("required", [])
    if any(key not in value for key in required):
        raise CodexError("structured result omitted a required field")
    properties = schema.get("properties", {})
    if schema.get("additionalProperties") is False and any(key not in properties for key in value):
        raise CodexError("structured result has an unapproved field")
    for key, rule in properties.items():
        if key not in value:
            continue
        item = value[key]
        kind = rule.get("type")
        if kind == "string" and not isinstance(item, str):
            raise CodexError("result field {} must be a string".format(key))
        if kind == "boolean" and not isinstance(item, bool):
            raise CodexError("result field {} must be boolean".format(key))
        if kind == "integer" and (not isinstance(item, int) or isinstance(item, bool)):
            raise CodexError("result field {} must be an integer".format(key))
        if kind == "array" and not isinstance(item, list):
            raise CodexError("result field {} must be an array".format(key))
        if kind == "object" and not isinstance(item, dict):
            raise CodexError("result field {} must be an object".format(key))
        if "enum" in rule and item not in rule["enum"]:
            raise CodexError("result field {} is outside its allowed vocabulary".format(key))
        if isinstance(item, str) and len(item) > int(rule.get("maxLength", 20_000)):
            raise CodexError("result field {} is too long".format(key))
        if isinstance(item, list):
            if len(item) > int(rule.get("maxItems", 100)):
                raise CodexError("result field {} has too many entries".format(key))
            nested = rule.get("items", {})
            for child in item:
                if nested.get("type") == "string" and not isinstance(child, str):
                    raise CodexError("result array {} must contain strings".format(key))
                if nested.get("type") == "object":
                    validate_schema(child, nested)
