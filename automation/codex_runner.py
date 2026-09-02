"""Noninteractive Codex adapter with capability probing and redacted events."""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
import time
import os
from typing import Any, Callable, Mapping


class CodexError(RuntimeError):
    pass


_SECRET = re.compile(r"(?i)(api[_-]?key|token|password|authorization|bearer)\s*([=:])\s*(?:bearer\s+)?[^\s,;]+|\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{16,})\b")
_EMAIL = re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b")
_ENV_SECRET = re.compile(r"(?i)(token|secret|password|authorization|api[_-]?key|credential)")


# GPT-5.6 support is a Codex CLI compatibility contract, not an API model
# fallback. Keep this as a string for clear user-facing remediation, and parse
# it with the standard library below rather than adding a version dependency.
MIN_GPT56_CODEX_CLI = "0.144.0"
UPGRADE_REMEDIATION = "codex --upgrade"
_SEMVER = re.compile(
    r"(?<![0-9.])(?P<major>0|[1-9][0-9]*)\.(?P<minor>0|[1-9][0-9]*)\."
    r"(?P<patch>0|[1-9][0-9]*)(?P<prerelease>-(?:[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?(?![0-9.])"
)


def redact(value: str) -> str:
    """Keep useful failure context while removing credential-like values."""
    value = _SECRET.sub(lambda match: ((match.group(1) or "credential") + (match.group(2) or "=") + "[REDACTED]"), value)
    return _EMAIL.sub("[REDACTED_EMAIL]", value)


@dataclass(frozen=True)
class Capability:
    version: str
    help_text: str
    supports_exec: bool
    supports_model_option: bool
    config_option: str | None
    supports_sandbox_option: bool
    structured_mode: str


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


_CONFIG_KEY_VALUE = re.compile(r"(?i)\b(?:key|name)\s*=\s*(?:value|val)\b")
_SIGN_IN_FAILURE = re.compile(
    r"(?i)\b(?:not\s+(?:signed|logged)\s+in|unauthenticated|"
    r"authentication\s+(?:is\s+)?(?:required|failed)|login\s+(?:is\s+)?required|"
    r"please\s+(?:sign|log)\s+in)\b"
)
_MODEL_OR_VERSION_FAILURE = re.compile(
    r"(?is)(?:\b(?:model|entitlement|subscription|plan|gpt-[0-9]|codex\s+cli|cli\s+version)\b.{0,160}"
    r"\b(?:unavailable|not\s+available|not\s+supported|unsupported|not\s+enabled|not\s+entitled|"
    r"denied|forbidden|requires?\s+(?:a\s+)?(?:newer\s+)?(?:version|upgrade))\b|"
    r"\b(?:unavailable|not\s+available|not\s+supported|unsupported|not\s+enabled|not\s+entitled|"
    r"denied|forbidden)\b.{0,160}\b(?:model|entitlement|subscription|plan|gpt-[0-9]|codex\s+cli)\b)"
)
_PROMPT_TRANSPORT_FAILURE = re.compile(
    r"(?i)\b(?:no\s+prompt\s+provided\s+via\s+stdin|"
    r"(?:empty|missing)\s+(?:prompt|stdin)|prompt\s+transport)\b"
)
_SIGN_IN_FAILURE_MARKER = "real configured Codex profile dry run detected a sign-in failure"
_PROFILE_OPTIONS_WITH_VALUES = frozenset({"--model", "--config", "-c", "--sandbox"})


def _semantic_version(version_text: str) -> tuple[tuple[int, int, int], bool, str] | None:
    """Parse one SemVer-like CLI version using only the standard library.

    The CLI's output includes a product prefix (for example, ``codex-cli
    0.135.0``), so the gate accepts exactly one semantic version token rather
    than depending on one particular prefix. A prerelease of the exact minimum
    is correctly ordered below that final release.
    """
    matches = list(_SEMVER.finditer(version_text))
    if len(matches) != 1:
        return None
    match = matches[0]
    return (
        (int(match.group("major")), int(match.group("minor")), int(match.group("patch"))),
        match.group("prerelease") is not None,
        match.group(0),
    )


def require_minimum_gpt56_codex_cli(version_text: str) -> None:
    """Fail closed before any GPT-5.6 profile dry run on an old/malformed CLI."""
    minimum = (0, 144, 0)
    parsed = _semantic_version(version_text)
    if parsed is None:
        reason = "installed Codex CLI did not report one parseable semantic version"
    else:
        version, prerelease, rendered = parsed
        if version > minimum or (version == minimum and not prerelease):
            return
        reason = "installed Codex CLI {} is below required {}".format(rendered, MIN_GPT56_CODEX_CLI)
    raise CodexError(
        "CHECKPOINT: {}. Run exactly: {}".format(reason, UPGRADE_REMEDIATION)
    )


def _advertised_config_option(exec_help: str) -> str | None:
    """Return an advertised generic TOML override flag, preferring ``--config``.

    The argument metavariable is deliberately part of the contract.  Merely
    seeing a flag named ``--config`` is not enough: it must advertise the
    generic ``key=value`` interface that the generated TOML override uses.
    """
    for option in ("--config", "-c"):
        pattern = re.compile(r"(?<![\w-]){}(?![\w-])".format(re.escape(option)))
        if any(pattern.search(line) and _CONFIG_KEY_VALUE.search(line) for line in exec_help.splitlines()):
            return option
    return None


def interpret_capability(version_text: str, root_help: str, exec_help: str) -> Capability:
    """Interpret the installed CLI's advertised surface in one place."""
    require_minimum_gpt56_codex_cli(version_text)
    text = root_help + "\n" + exec_help
    # A real bootstrap must use a structured-output mechanism which the
    # installed CLI itself advertises.  Never invent an output flag here.
    if "--output-schema" in exec_help and "--output-last-message" in exec_help:
        structured_mode = "schema-last-message"
    elif "--json" in exec_help:
        structured_mode = "json-stdout"
    else:
        structured_mode = ""
    return Capability(
        version=redact(version_text.strip())[:500],
        help_text=redact(text)[:20_000],
        supports_exec=re.search(r"(?m)^\s*exec\b", root_help) is not None,
        supports_model_option="--model" in exec_help,
        config_option=_advertised_config_option(exec_help),
        supports_sandbox_option="--sandbox" in exec_help,
        structured_mode=structured_mode,
    )


def require_capability(capability: Capability) -> str:
    """Fail closed unless the CLI advertises every surface the profile needs."""
    missing: list[str] = []
    if not capability.supports_exec:
        missing.append("exec")
    if not capability.supports_model_option:
        missing.append("--model")
    if capability.config_option is None:
        missing.append("generic --config/-c key=value")
    if not capability.supports_sandbox_option:
        missing.append("--sandbox")
    if not capability.structured_mode:
        missing.append("structured output")
    if missing:
        raise CodexError("CHECKPOINT: installed Codex capability mismatch (missing: {})".format(", ".join(missing)))
    return capability.config_option


def is_sign_in_failure(error: BaseException) -> bool:
    """Only an observed authentication failure may be remediated interactively."""
    return _SIGN_IN_FAILURE_MARKER in str(error)


def requires_codex_upgrade(error: BaseException) -> bool:
    """Identify the one version-gate path with its one authorized remediation."""
    return UPGRADE_REMEDIATION in str(error)


def _dry_run_failure_classification(details: str) -> str:
    """Classify only bounded, redacted CLI text for bootstrap remediation."""
    if _PROMPT_TRANSPORT_FAILURE.search(details):
        return "prompt-transport"
    if _SIGN_IN_FAILURE.search(details):
        return "sign-in"
    if _MODEL_OR_VERSION_FAILURE.search(details):
        return "model-or-version"
    return "other"


def _require_prompt_safe_profile_arguments(arguments: tuple[str, ...], profile_name: str,
                                           source: str) -> None:
    """Reject configured positional prompt sources before invoking ``codex exec``.

    Profiles contain the ``exec`` subcommand followed by options and their
    values.  The only positional prompt source is supplied later by this
    runner as one terminal ``-`` sentinel, with the actual prompt passed to
    ``subprocess.run(input=...)``.  A configured bare argument could instead
    be interpreted as a prompt; a configured ``-`` would create a second stdin
    source.  Neither is safe or portable across supported Codex CLI versions.
    """
    if not arguments or arguments[0] != "exec":
        raise CodexError("CHECKPOINT: profile {} {} must begin with codex exec".format(profile_name, source))
    index = 1
    while index < len(arguments):
        argument = arguments[index]
        if argument in {"-", "--"}:
            raise CodexError(
                "CHECKPOINT: profile {} {} contains a configured stdin sentinel or positional terminator".format(
                    profile_name, source
                )
            )
        if not argument.startswith("-"):
            raise CodexError(
                "CHECKPOINT: profile {} {} contains a positional prompt or unbound option value".format(
                    profile_name, source
                )
            )
        if argument in _PROFILE_OPTIONS_WITH_VALUES:
            if index + 1 >= len(arguments):
                raise CodexError(
                    "CHECKPOINT: profile {} {} has an option without its required value".format(profile_name, source)
                )
            value = arguments[index + 1]
            if value in {"-", "--"}:
                raise CodexError(
                    "CHECKPOINT: profile {} {} contains a configured stdin sentinel or positional terminator".format(
                        profile_name, source
                    )
                )
            index += 2
        else:
            index += 1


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
            result = subprocess.run(
                [self.binary, *arguments], input=stdin.encode("utf-8") if stdin is not None else None,
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout,
                check=False, cwd=cwd, env=self._environment(),
            )
            return subprocess.CompletedProcess(
                result.args, result.returncode,
                result.stdout.decode("utf-8", "strict"), result.stderr.decode("utf-8", "strict"),
            )
        except (OSError, UnicodeDecodeError, subprocess.TimeoutExpired) as error:
            raise CodexError("Codex command did not complete") from error

    def detect(self, cwd: Path | None = None) -> Capability:
        version = self._run(["--version"], cwd=cwd)
        help_result = self._run(["--help"], cwd=cwd)
        exec_help = self._run(["exec", "--help"], cwd=cwd)
        if version.returncode or help_result.returncode or exec_help.returncode:
            raise CodexError("unable to inspect installed Codex CLI")
        root_text = help_result.stdout + "\n" + help_result.stderr
        exec_text = exec_help.stdout + "\n" + exec_help.stderr
        return interpret_capability(version.stdout, root_text, exec_text)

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

    def _load_profile_cache(self) -> dict[str, dict[str, str]]:
        if self.profile_cache_path is None or not self.profile_cache_path.exists():
            return {}
        try:
            value = json.loads(self.profile_cache_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            raise CodexError("profile capability cache is unreadable") from error
        if not isinstance(value, dict) or any(
            not isinstance(name, str) or not isinstance(metadata, dict) or
            any(not isinstance(key, str) or not isinstance(item, str) for key, item in metadata.items())
            for name, metadata in value.items()
        ):
            raise CodexError("profile capability cache is malformed")
        return value

    def _store_profile_cache(self, values: Mapping[str, Mapping[str, str]]) -> None:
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

    @staticmethod
    def _dry_run_schema() -> dict[str, Any]:
        return {
            "type": "object", "additionalProperties": False,
            "required": ["verdict"],
            "properties": {"verdict": {"type": "string", "enum": ["DRY_RUN_OK"]}},
        }

    def _structured_result(self, profile: Profile, capability: Capability, prompt: str,
                           schema: Mapping[str, Any], cwd: Path, timeout: int) -> tuple[subprocess.CompletedProcess[str], str]:
        """Run an advertised structured Codex command and return its JSON text.

        ``--output-schema`` plus ``--output-last-message`` is Codex's stable
        file contract.  A JSON stdout mode is permitted only when its own help
        advertises it.  This keeps bootstrap and normal work from guessing CLI
        options or parsing progress output as an answer.
        """
        if not isinstance(prompt, str) or not prompt:
            raise CodexError("CHECKPOINT: prompt transport requires a non-empty prompt")
        _require_prompt_safe_profile_arguments(profile.arguments, profile.name, "arguments")

        def invocation(*structured_options: str) -> tuple[str, ...]:
            arguments = (*profile.arguments, *structured_options, "-")
            if arguments[-1] != "-" or arguments.count("-") != 1:
                raise CodexError("CHECKPOINT: structured Codex invocation must have exactly one terminal stdin sentinel")
            return arguments

        if capability.structured_mode == "schema-last-message":
            with tempfile.TemporaryDirectory(prefix="sff-codex-json-") as temporary:
                root = Path(temporary)
                schema_path = root / "result-schema.json"
                result_path = root / "result.json"
                schema_path.write_text(json.dumps(schema, sort_keys=True), encoding="utf-8")
                result = self._run(
                    invocation("--output-schema", str(schema_path), "--output-last-message", str(result_path)),
                    stdin=prompt, timeout=timeout, cwd=cwd,
                )
                try:
                    text = result_path.read_text(encoding="utf-8") if result.returncode == 0 else ""
                except OSError as error:
                    raise CodexError("Codex did not write its advertised structured result") from error
                return result, text
        if capability.structured_mode == "json-stdout":
            result = self._run(invocation("--json"), stdin=prompt, timeout=timeout, cwd=cwd)
            return result, result.stdout
        raise CodexError("CHECKPOINT: installed Codex CLI has no advertised structured-output mechanism")

    def _real_profile_dry_run(self, profile: Profile, capability: Capability) -> None:
        """Exercise the exact configured invocation in an isolated disposable repo."""
        if profile.probe_arguments != profile.arguments:
            raise CodexError("CHECKPOINT: profile dry-run arguments must exactly equal the configured invocation")
        with tempfile.TemporaryDirectory(prefix="sff-codex-dry-run-") as temporary:
            worktree = Path(temporary) / "safe-worktree"
            worktree.mkdir(mode=0o700)
            try:
                initialized = subprocess.run(
                    ["git", "init", "--initial-branch=dry-run", str(worktree)], text=True,
                    stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30, check=False,
                    env=self._environment(),
                )
            except (OSError, subprocess.TimeoutExpired) as error:
                raise CodexError("CHECKPOINT: could not create safe git worktree for Codex dry run") from error
            if initialized.returncode:
                raise CodexError("CHECKPOINT: could not initialize safe git worktree for Codex dry run")
            prompt = 'Return exactly the JSON object required by the supplied schema: {"verdict":"DRY_RUN_OK"}. Do not read, write, commit, or merge files.'
            result, text = self._structured_result(profile, capability, prompt, self._dry_run_schema(), worktree, 90)
            if result.returncode:
                details = redact(result.stderr + "\n" + result.stdout)
                classification = _dry_run_failure_classification(details)
                if classification == "prompt-transport":
                    raise CodexError("CHECKPOINT: PROMPT_TRANSPORT_REJECTED")
                if classification == "sign-in":
                    raise CodexError("CHECKPOINT: " + _SIGN_IN_FAILURE_MARKER)
                if classification == "model-or-version":
                    raise CodexError("CHECKPOINT: real configured Codex profile dry run failed (configured model entitlement or CLI compatibility unavailable)")
                raise CodexError("CHECKPOINT: real configured Codex profile dry run failed (configured invocation or service unavailable)")
            try:
                value = json.loads(text)
            except json.JSONDecodeError as error:
                raise CodexError("CHECKPOINT: real configured Codex profile dry run emitted malformed JSON") from error
            validate_schema(value, self._dry_run_schema())

    def validate_profile(self, profile_name: str, cwd: Path | None = None) -> Capability:
        capability = self.detect(cwd)
        try:
            profile = self.profiles[profile_name]
        except KeyError as error:
            raise CodexError("CHECKPOINT: requested Codex profile is not configured: " + profile_name) from error
        if not profile.arguments or not profile.probe_arguments:
            raise CodexError("CHECKPOINT: configure exact per-profile invocation and probe arrays")
        if ("--model" not in profile.arguments or
                profile.arguments.index("--model") + 1 >= len(profile.arguments) or
                profile.arguments[profile.arguments.index("--model") + 1] != profile.identifier):
            raise CodexError("CHECKPOINT: profile argument array does not select its exact configured identifier")
        if profile.workspace_mode not in {"workspace-write", "read-only"} or profile.network_enabled or profile.merge_enabled:
            raise CodexError("CHECKPOINT: profile sandbox contract must specify workspace-only, no-network, no-merge execution")
        if any(_SECRET.search(argument) for argument in [*profile.arguments, *profile.probe_arguments]):
            raise CodexError("CHECKPOINT: credential-like text is forbidden in local Codex profile arguments")
        config_option = require_capability(capability)
        if (config_option not in profile.arguments or
                profile.arguments.index(config_option) + 1 >= len(profile.arguments) or
                not re.fullmatch(r'model_reasoning_effort="[^"]+"', profile.arguments[profile.arguments.index(config_option) + 1])):
            raise CodexError("CHECKPOINT: profile argument array must preserve a quoted model_reasoning_effort override")
        if ("--sandbox" not in profile.arguments or
                profile.arguments.index("--sandbox") + 1 >= len(profile.arguments) or
                profile.arguments[profile.arguments.index("--sandbox") + 1] != profile.workspace_mode):
            raise CodexError("CHECKPOINT: profile argument array does not select its declared sandbox mode")
        _require_prompt_safe_profile_arguments(profile.arguments, profile.name, "arguments")
        _require_prompt_safe_profile_arguments(profile.probe_arguments, profile.name, "probe_arguments")
        if profile.probe_arguments != profile.arguments:
            raise CodexError("CHECKPOINT: profile dry-run arguments must exactly equal the configured invocation")
        fingerprint = self._fingerprint(capability, profile)
        cached = self._load_profile_cache()
        if cached.get(profile_name, {}).get("fingerprint") != fingerprint:
            self._real_profile_dry_run(profile, capability)
            # Deliberately cache only nonsecret, minimal local metadata.
            cached[profile_name] = {
                "fingerprint": fingerprint,
                "version": capability.version,
                "structured_mode": capability.structured_mode,
            }
            self._store_profile_cache(cached)
        return capability

    def _event(self, name: str, value: Mapping[str, Any]) -> None:
        self.event_dir.mkdir(parents=True, exist_ok=True)
        # Events contain only fixed summaries and schema-validated final data;
        # raw assistant output is intentionally never persisted.
        (self.event_dir / name).write_text(json.dumps(value, sort_keys=True, indent=2) + "\n", encoding="utf-8")

    def run(self, prompt: str, schema: Mapping[str, Any], profile_name: str,
            event_key: str, cwd: Path | None = None,
            result_callback: Callable[[dict[str, Any]], None] | None = None
            ) -> dict[str, Any]:
        if not isinstance(prompt, str) or not prompt or len(prompt) > 500_000:
            raise CodexError("prompt is invalid")
        self.validate_profile(profile_name, cwd)
        profile = self.profiles[profile_name]
        began = time.monotonic()
        capability = self.detect(cwd)
        result, structured_text = self._structured_result(profile, capability, prompt, schema, cwd or Path.cwd(), self.timeout_seconds)
        digest = hashlib.sha256(structured_text.encode("utf-8", "replace")).hexdigest()
        event = {
            "event_key": event_key, "exit_code": result.returncode,
            "elapsed_seconds": round(time.monotonic() - began, 3),
            "stdout_sha256": digest, "profile": profile.name,
            "profile_identifier": profile.identifier,
            "profile_args_sha256": hashlib.sha256("\0".join(profile.arguments).encode("utf-8")).hexdigest(),
            "stderr_summary": redact(result.stderr.strip())[:500],
        }
        if result.returncode:
            classification = _dry_run_failure_classification(redact(result.stderr + "\n" + result.stdout))
            event["failure_classification"] = classification
            self._event(event_key + ".json", event)
            if classification == "prompt-transport":
                raise CodexError("PROMPT_TRANSPORT_REJECTED: Codex rejected the stdin prompt transport")
            raise CodexError("Codex returned a non-zero exit status")
        try:
            value = json.loads(structured_text)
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
        # The dispatcher supplies an atomic-ledger callback.  Invoke it inside
        # the runner, after schema/secret validation but before returning, so
        # a crash at the model-call boundary cannot expose a result without a
        # durable replay checkpoint.
        if result_callback is not None:
            result_callback(dict(value))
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
