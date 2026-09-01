"""Noninteractive Codex adapter with capability probing and redacted events."""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import re
import subprocess
import time
import os
from typing import Any, Mapping


class CodexError(RuntimeError):
    pass


_SECRET = re.compile(r"(?i)(api[_-]?key|token|password|authorization|bearer)\s*([=:])\s*(?:bearer\s+)?[^\s,;]+|\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{16,})\b")
_ENV_SECRET = re.compile(r"(?i)(token|secret|password|authorization|api[_-]?key|credential)")


def redact(value: str) -> str:
    """Keep useful failure context while removing credential-like values."""
    return _SECRET.sub(lambda match: ((match.group(1) or "credential") + (match.group(2) or "=") + "[REDACTED]"), value)


@dataclass(frozen=True)
class Capability:
    version: str
    help_text: str
    supports_exec: bool
    supports_model_option: bool


@dataclass(frozen=True)
class Profile:
    """A local, explicitly configured Codex profile invocation contract."""
    name: str
    identifier: str
    arguments: tuple[str, ...]
    probe_arguments: tuple[str, ...]
    workspace_mode: str
    network_enabled: bool
    merge_enabled: bool


class CodexRunner:
    """The exact CLI arguments come only from local configuration.

    The dispatcher never guesses a model flag or writes an API key.  The
    configured invocation must emit one JSON object matching the requested
    local schema.  Prompt text goes to standard input, not a shell command.
    """

    def __init__(self, binary: str, profiles: Mapping[str, Profile], event_dir: Path, timeout_seconds: int = 1800, profile_cache_path: Path | None = None):
        self.binary = binary
        self.profiles = dict(profiles)
        self.event_dir = event_dir
        self.timeout_seconds = timeout_seconds
        self.profile_cache_path = profile_cache_path
        if not self.profiles:
            raise CodexError("no local Codex profiles are configured")
        for profile in self.profiles.values():
            if any(not isinstance(item, str) or "\x00" in item for item in [*profile.arguments, *profile.probe_arguments]):
                raise CodexError("configured Codex arguments are not safe strings")

    @staticmethod
    def _environment() -> dict[str, str]:
        """Do not pass inherited token variables to the model subprocess."""
        return {key: value for key, value in os.environ.items() if not _ENV_SECRET.search(key)}

    def _run(self, arguments: list[str] | tuple[str, ...], stdin: str | None = None, timeout: int = 30, cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
        try:
            return subprocess.run([self.binary, *arguments], input=stdin, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout, check=False, cwd=cwd, env=self._environment())
        except (OSError, subprocess.TimeoutExpired) as error:
            raise CodexError("Codex command did not complete") from error

    def detect(self, cwd: Path | None = None) -> Capability:
        version = self._run(["--version"], cwd=cwd)
        help_result = self._run(["--help"], cwd=cwd)
        exec_help = self._run(["exec", "--help"], cwd=cwd)
        if version.returncode or help_result.returncode or exec_help.returncode:
            raise CodexError("unable to inspect installed Codex CLI")
        text = help_result.stdout + "\n" + help_result.stderr + "\n" + exec_help.stdout + "\n" + exec_help.stderr
        return Capability(
            version=redact(version.stdout.strip())[:500], help_text=redact(text)[:20_000],
            supports_exec=re.search(r"(?m)^\s*exec\b", text) is not None,
            supports_model_option="--model" in text,
        )

    def _fingerprint(self, capability: Capability, profile: Profile) -> str:
        material = {
            "version": capability.version,
            "help": hashlib.sha256(capability.help_text.encode("utf-8")).hexdigest(),
            "binary": self.binary,
            "profile": profile.name,
            "identifier": profile.identifier,
            "arguments": profile.arguments,
            "probe_arguments": profile.probe_arguments,
            "workspace_mode": profile.workspace_mode,
            "network_enabled": profile.network_enabled,
            "merge_enabled": profile.merge_enabled,
        }
        return hashlib.sha256(json.dumps(material, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()

    def _load_profile_cache(self) -> dict[str, str]:
        if self.profile_cache_path is None or not self.profile_cache_path.exists():
            return {}
        try:
            value = json.loads(self.profile_cache_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            raise CodexError("profile capability cache is unreadable") from error
        if not isinstance(value, dict) or any(not isinstance(name, str) or not isinstance(fingerprint, str) for name, fingerprint in value.items()):
            raise CodexError("profile capability cache is malformed")
        return value

    def _store_profile_cache(self, values: Mapping[str, str]) -> None:
        if self.profile_cache_path is None:
            return
        try:
            self.profile_cache_path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
            temporary = self.profile_cache_path.with_suffix(".tmp")
            temporary.write_text(json.dumps(dict(values), sort_keys=True) + "\n", encoding="utf-8")
            os.chmod(temporary, 0o600)
            os.replace(temporary, self.profile_cache_path)
        except OSError as error:
            raise CodexError("could not persist the local profile capability cache") from error

    def validate_profile(self, profile_name: str, cwd: Path | None = None) -> Capability:
        capability = self.detect(cwd)
        try:
            profile = self.profiles[profile_name]
        except KeyError as error:
            raise CodexError("CHECKPOINT: requested Codex profile is not configured: " + profile_name) from error
        if not profile.arguments or not profile.probe_arguments:
            raise CodexError("CHECKPOINT: configure exact per-profile invocation and probe arrays")
        if not capability.supports_exec:
            raise CodexError("CHECKPOINT: installed Codex CLI does not advertise noninteractive exec support")
        if profile.identifier not in profile.arguments:
            raise CodexError("CHECKPOINT: profile argument array does not select its exact configured identifier")
        if profile.workspace_mode not in {"workspace-write", "read-only"} or profile.network_enabled or profile.merge_enabled:
            raise CodexError("CHECKPOINT: profile sandbox contract must specify workspace-only, no-network, no-merge execution")
        if any(_SECRET.search(argument) for argument in [*profile.arguments, *profile.probe_arguments]):
            raise CodexError("CHECKPOINT: credential-like text is forbidden in local Codex profile arguments")
        fingerprint = self._fingerprint(capability, profile)
        cached = self._load_profile_cache()
        if cached.get(profile_name) != fingerprint:
            probe = self._run(profile.probe_arguments, cwd=cwd)
            if probe.returncode:
                raise CodexError("CHECKPOINT: configured profile capability probe failed")
            cached[profile_name] = fingerprint
            self._store_profile_cache(cached)
        return capability

    def _event(self, name: str, value: Mapping[str, Any]) -> None:
        self.event_dir.mkdir(parents=True, exist_ok=True)
        # Events contain only fixed summaries and schema-validated final data;
        # raw assistant output is intentionally never persisted.
        (self.event_dir / name).write_text(json.dumps(value, sort_keys=True, indent=2) + "\n", encoding="utf-8")

    def run(self, prompt: str, schema: Mapping[str, Any], profile_name: str, event_key: str, cwd: Path | None = None) -> dict[str, Any]:
        if not isinstance(prompt, str) or len(prompt) > 500_000:
            raise CodexError("prompt is invalid")
        self.validate_profile(profile_name, cwd)
        profile = self.profiles[profile_name]
        began = time.monotonic()
        result = self._run(profile.arguments, stdin=prompt, timeout=self.timeout_seconds, cwd=cwd)
        digest = hashlib.sha256(result.stdout.encode("utf-8", "replace")).hexdigest()
        event = {
            "event_key": event_key, "exit_code": result.returncode,
            "elapsed_seconds": round(time.monotonic() - began, 3),
            "stdout_sha256": digest, "profile": profile.name,
            "profile_identifier": profile.identifier,
            "profile_args_sha256": hashlib.sha256("\0".join(profile.arguments).encode("utf-8")).hexdigest(),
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
        if _SECRET.search(json.dumps(value, sort_keys=True)):
            self._event(event_key + ".json", event)
            raise CodexError("Codex result contains credential-like data")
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
