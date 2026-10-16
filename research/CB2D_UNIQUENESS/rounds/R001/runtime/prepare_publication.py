"""Prepare a task-only archive after the owned native run has stopped.

This script neither starts researchers nor changes goals, services, or Git refs.
Publication is a separate explicit Git operation by the single writer.
"""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

RUNTIME = Path(__file__).resolve().parent
ROUND = RUNTIME.parent
REPO = ROUND.parents[3]
GEN = RUNTIME / "native/generation"
RESULTS = GEN / "results/cb2d/CB2D-R001-20261016"
REFS = GEN / "data/cb2d/CB2D-R001-20261016.refs"
DELIVERY = ROUND / "delivery"
PUBLIC = {}
MAPPING = []


def digest(data):
    return hashlib.sha256(data).hexdigest()


def remember(path):
    data = path.read_bytes()
    PUBLIC[path.relative_to(REPO).as_posix()] = {
        "bytes": len(data), "sha256": digest(data),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }


def publish_copy(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    data = source.read_bytes()
    if target.exists() and target.read_bytes() != data:
        raise RuntimeError(f"Existing archive differs; version it instead of overwriting: {target}")
    if source != target:
        target.write_bytes(data)
    remember(target)
    MAPPING.append({"local_source": str(source), "publication_path": target.relative_to(REPO).as_posix(), "sha256": digest(data)})


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    remember(path)


if not (RUNTIME / "NATIVE_PROCESS_STOP.json").is_file():
    raise SystemExit("Native run is still active; do not archive a moving final result.")
if not (RESULTS / "RESULT.md").is_file():
    raise SystemExit("No complete native result exists yet.")

DELIVERY.mkdir(parents=True, exist_ok=True)
for folder in ["input", "runtime", "results", "delivery"]:
    remember(ROUND / folder / ".gitattributes")
for source in sorted((ROUND / "input").rglob("*")):
    if source.is_file():
        remember(source)

# Every research/review draft and request is retained. Bulk retrieved webpages
# and full papers remain locally preserved with hashes, not republished.
for source in sorted(RESULTS.rglob("*")):
    if not source.is_file():
        continue
    rel = source.relative_to(RESULTS)
    if "raw" in rel.parts or source.name.startswith(("search_", "web_")) or "_raw" in source.stem:
        continue
    if source.suffix.lower() not in {".md", ".json", ".jsonl", ".mmd", ".sha256", ".py", ".ps1", ".tex"}:
        continue
    publish_copy(source, ROUND / "results" / rel)

direct_names = {
    "INPUT_VERIFICATION.json", "PROJECT_BINDING.json", "RUN_CLOCK.json",
    "GOAL_CREATE_RESPONSE.json", "GOAL_PAUSE_RESPONSE.json",
    "NATIVE_MAIN_PROMPT.md", "NATIVE_MAIN_DISPATCH.json", "NATIVE_MAIN_PROCESS.json",
    "NATIVE_MODEL_RECEIPTS.json", "NATIVE_SOURCE_HASHES.json",
    "NATIVE_MAIN_FINAL.md", "NATIVE_PROCESS_STOP.json", "VERIFIER_PROCESS.json",
    "NATIVE_ROLE_LIFECYCLE_OBSERVED.json",
    "VERIFIER_HEALTH.json", "VERIFIER_MCP_RESOLUTION.json", "HORIZON_DOCTOR.txt",
    "REMOTE_HEADS.tsv", "SOURCE_REQUEST_BATCH_001.json", "STOP_EVIDENCE.json",
    "FROZEN_PACKET_BYTE_CHECK.json", "capture_child_models.py", "capture_lifecycle.py",
    "capture_transcript.py", "remote_readback.py", "run_native.py", "acquire_sources.py",
    "APP_TRANSCRIPT_EXPORT_LIMITATION.json", "NATIVE_RUN_ERROR_OBSERVATIONS.json",
    "SUPERVISOR_FINAL_AUDIT.json", "final_audit.py",
    "NATIVE_SNAPSHOT_POSTSTOP_AUDIT.json",
}
for source in sorted(RUNTIME.iterdir()):
    if source.is_file() and (source.name in direct_names or source.name.startswith(("SUPERVISOR_HANDOFF_", "SOURCE_REQUEST_BATCH_")) and source.suffix == ".json" or source.name == "SUPERVISOR_SOURCE_NOTICE_RESPONSE.json"):
        remember(source)

for source in sorted((GEN / "memory/cb2d/CB2D-R001-20261016").glob("*")):
    if source.is_file():
        publish_copy(source, RUNTIME / "evidence/memory" / source.name)
for source in sorted((GEN / "runtime").glob("*")):
    if source.is_file() and source.suffix in {".md", ".json", ".jsonl"} and "raw" not in source.stem:
        publish_copy(source, RUNTIME / "evidence/native_runtime" / source.name)
for name in ["ACTUAL_CONTROL_MCP_EVENTS.jsonl", "NATIVE_ROLE_LIFECYCLE_OBSERVED.json", "INDEX.json", "README.md"]:
    source = GEN / "runtime/TRANSCRIPT_EVIDENCE" / name
    if source.is_file():
        publish_copy(source, RUNTIME / "evidence/transcript" / name)
for name in ["SOURCE_CATALOG.json", "SOURCE_ADDITIONS.jsonl", "BRANCH_SCREEN_INDEX.json"]:
    source = REFS / name
    if source.is_file():
        publish_copy(source, RUNTIME / "evidence/source_indexes" / name)
for role in ["generation", "verification"]:
    publish_copy(RUNTIME / "native" / role / "AGENTS.md", RUNTIME / "evidence/contracts" / (role + "_AGENTS.md"))
environment_raw = (RUNTIME / 'ENVIRONMENT_RECEIPTS.json').read_bytes()
environment = json.loads(environment_raw)
for component in environment.get('components', {}).values():
    status = component.get('status')
    if isinstance(status, dict) and 'stdout' in status:
        lines = status['stdout'].splitlines()
        component['status'] = {'returncode': status.get('returncode'), 'dirty': bool(lines),
                               'entry_count': len(lines),
                               'omission': 'Unrelated installed-workspace filenames omitted from publication; exact original read-only return remains local.'}
environment['original_receipt_sha256'] = digest(environment_raw)
write_json(RUNTIME / 'evidence/ENVIRONMENT_PUBLIC.json', environment)
if (GEN / "SOURCE_REQUESTS.md").is_file():
    publish_copy(GEN / "SOURCE_REQUESTS.md", RUNTIME / "evidence/source_indexes/SOURCE_REQUESTS.md")
for source in sorted(DELIVERY.glob("*.md")):
    remember(source)

# Preserve full raw local provenance and make its exact identity auditable.
raw_index = []
for source in sorted(RUNTIME.rglob("*")):
    if not source.is_file() or "__pycache__" in source.parts or "evidence" in source.relative_to(RUNTIME).parts:
        continue
    data = source.read_bytes()
    raw_index.append({"local_path": source.relative_to(ROUND).as_posix(), "bytes": len(data), "sha256": digest(data)})
write_json(DELIVERY / "LOCAL_EVIDENCE_INDEX.json", {"status": "PRESERVED_LOCALLY", "files": raw_index})
write_json(DELIVERY / "ARTIFACT_MAP.json", {"copies": MAPPING})
remember(Path(__file__))

manifest = {"task": "CB2D-R001-20261016", "prepared_at_utc": datetime.now(timezone.utc).isoformat(),
            "input_commit": "dc01325b6479331ee2a272a5f96cfba102964387", "files": PUBLIC.copy(),
            "exclusions": "Bulk old source bodies, downloaded whole papers, caches and private provider rollouts remain local; exact historical sources are referenced by commit/path/hash. No unrelated project files are published."}
write_json(DELIVERY / "MANIFEST.json", manifest)
paths = sorted(PUBLIC)
(RUNTIME / "PUBLICATION_PATHS.txt").write_text("\n".join(paths) + "\n", encoding="utf-8")
print(json.dumps({"files": len(paths), "bytes": sum(x["bytes"] for x in PUBLIC.values()), "pathspec": str(RUNTIME / "PUBLICATION_PATHS.txt")}, ensure_ascii=False))
