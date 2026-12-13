"""Submit an exact S/P packet to the local native verifier, or bind a saved return."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SERVICE_RESULTS = Path("C:/Users/dell/src/Rethlas/agents/verification/results")
ENDPOINT = "http://127.0.0.1:8092/verify"


def sha(data):
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def save(path, value):
    path.write_bytes((json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode())


def dispatch(folder, source, scope):
    proof = source.read_bytes().decode("utf-8")
    section_text = proof.replace("\r\n", "\n")
    statement = section_text.split("\n## Statement\n", 1)[1].split("\n## Proof\n", 1)[0].strip()
    folder.mkdir(exist_ok=False)
    request = {"statement": statement, "proof": proof}
    save(folder / "request.json", request)
    save(folder / "dispatch.json", {
        "time_utc": datetime.now(timezone.utc).isoformat(), "endpoint": ENDPOINT,
        "statement_sha256": sha(statement), "proof_sha256": sha(proof), "scope": scope,
    })
    body = json.dumps(request, ensure_ascii=False).encode("utf-8")
    signed_request = urllib.request.Request(
        ENDPOINT, data=body, headers={"Content-Type": "application/json"}, method="POST"
    )
    with urllib.request.urlopen(signed_request, timeout=21600) as result:
        response = result.read()
    (folder / "response-body.json").write_bytes(response)
    print("Native HTTP response saved.", flush=True)


def bind(folder):
    request = json.loads((folder / "request.json").read_bytes())
    manifest = json.loads((folder / "dispatch.json").read_bytes())
    body = (folder / "response-body.json").read_bytes()
    returned = json.loads(body)
    statement_digest = sha(request["statement"])
    assert manifest["statement_sha256"] == statement_digest
    assert manifest["proof_sha256"] == sha(request["proof"])
    matches = []
    for native in SERVICE_RESULTS.glob("*_" + statement_digest[:12]):
        if not (native / "verification.json").exists():
            continue
        raw_prompt = (native / "prompt.md").read_bytes().decode("utf-8")
        # Undo the Windows text writer's added CR while preserving any CR
        # that was already in the submitted proof's newline.
        prompt = raw_prompt.replace("\r\n", "\n")
        verification = json.loads((native / "verification.json").read_bytes())
        if all(request[key] in prompt for key in ("statement", "proof")) and verification == returned:
            matches.append(native)
    if len(matches) != 1:
        raise ValueError(f"Expected one native run carrying both exact inputs and return. Found {len(matches)}.")
    native = matches[0]
    names = ("prompt.md", "log.md", "verification.json")
    for name in names:
        shutil.copyfile(native / name, folder / name)
    report = returned["verification_report"]
    binding = {
        "run_id": native.name, "statement_sha256": statement_digest,
        "proof_sha256": sha(request["proof"]), "body_sha256": sha(body),
        "service_sources_sha256": {name: sha((folder / name).read_bytes()) for name in names},
        "input_strings_present_in_native_prompt": True,
        "prompt_newline_comparison": "exact request strings after reversing one Windows text-write CRLF translation, raw prompt retained",
        "response_equals_native_result": True,
        "verdict": returned["verdict"], "gaps": report["gaps"],
        "critical_errors": report["critical_errors"], "scope": manifest["scope"],
    }
    save(folder / "binding.json", binding)
    print(native.name, returned["verdict"], "gaps", len(report["gaps"]), "errors", len(report["critical_errors"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["dispatch", "bind"])
    parser.add_argument("folder", type=Path)
    parser.add_argument("--source", type=Path)
    parser.add_argument("--scope")
    args = parser.parse_args()
    if args.action == "dispatch":
        if not args.source or not args.scope:
            parser.error("dispatch needs --source and --scope")
        dispatch(ROOT / args.folder, ROOT / args.source, args.scope)
    bind(ROOT / args.folder)
