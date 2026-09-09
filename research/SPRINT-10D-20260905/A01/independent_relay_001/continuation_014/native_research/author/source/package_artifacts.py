"""Package and check only the authorized C014 artifacts; Python stdlib only.

Run from the generation workspace:
  python results/relay001/continuation_014/source/package_artifacts.py prepare
  python results/relay001/continuation_014/source/package_artifacts.py verify

This is an integrity check, not a mathematical verifier.
"""
from pathlib import Path
import hashlib
import json
import re
import sys
from datetime import datetime, timezone

ROOT = Path.cwd().resolve()
BASE = ROOT / "results/relay001/continuation_014"
REFS = ROOT / "data/relay001/continuation_014.refs"
LOGS = ROOT / "logs/relay001/continuation_014"
MEM = ROOT / "memory/relay001/continuation_014"
INPUT = ROOT / "data/relay001/continuation_014.md"
SELF = Path(__file__).resolve()
assert SELF == BASE / "source/package_artifacts.py", "Run from the exact workspace."


def checked(path):
    path = path.resolve()
    assert path == ROOT or ROOT in path.parents
    return path


def put(path, text):
    path = checked(path)
    assert BASE in path.parents
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def digest(path):
    return hashlib.sha256(checked(path).read_bytes()).hexdigest()


def repair_inline_math(text):
    """Repair escaped delimiters lost in the first draft's string transport."""
    text = text.replace(r"\(", "$").replace(r"\)", "$")
    output = []
    display = False
    single_math = {"k", "d", "j", "D", "H", "W", "Q", "u", "h", "w",
                   "t", "r", "x", "n", "m", "v", "f", "U", "V"}
    for line in text.splitlines():
        if line.strip() == r"\[":
            display = True
        if display:
            output.append(line)
            if line.strip() == r"\]":
                display = False
            continue
        out, i, in_math = [], 0, False
        while i < len(line):
            c = line[i]
            if c == "$":
                in_math = not in_math
                out.append(c)
                i += 1
                continue
            if c == "(" and not in_math:
                depth, j = 1, i + 1
                while j < len(line) and depth:
                    depth += (line[j] == "(") - (line[j] == ")")
                    j += 1
                if depth == 0:
                    body = line[i + 1:j - 1]
                    mathematical = (
                        body in single_math
                        or "\\" in body or "_" in body
                        or any(s in body for s in ["^", "=", "<", ">"])
                        or re.fullmatch(r"[a-z](,[a-z])+", body) is not None
                    )
                    if mathematical:
                        out.extend(["$", body, "$"])
                        i = j
                        continue
            out.append(c)
            i += 1
        output.append("".join(out))
    return "\n".join(output) + "\n"


FROZEN_NAMES = [
    "STATEMENT.md", "PROOF.md",
    "MECHANISM_TESTS_STATEMENT.md", "MECHANISM_TESTS_PROOF.md",
    "RESEARCH.md", "PUBLIC_SOURCES.md", "DEPENDENCY_GRAPH.mmd",
    "blueprint.md", "ORIGINAL_TARGET.md", "INPUT_SNAPSHOT.md",
    "PRELIMINARY_JUDGMENT.md", "EXECUTION_PROVENANCE.json",
    "helper_physical_attack.md", "helper/STATEMENT.md", "helper/PROOF.md",
    "helper/sphere_scan.py", "source/package_artifacts.py",
]
FROZEN_REFS = [
    "downloads/Kirsch1993.pdf", "downloads/Kirsch1993.txt",
    "downloads/Ikehata1912.05139.pdf", "downloads/Ikehata1912.05139.txt",
]


def current_target():
    full = INPUT.read_text(encoding="utf-8-sig")
    mathematical_section = full.split("## Independent research protocol", 1)[0]
    assert mathematical_section.startswith("# A fixed-incidence inverse obstacle problem")
    return mathematical_section.split("\n", 1)[1].strip()


def prepare():
    for name in ["STATEMENT.md", "PROOF.md"]:
        path = BASE / name
        put(path, repair_inline_math(path.read_text(encoding="utf-8")))
    (BASE / "INPUT_SNAPSHOT.md").write_bytes(INPUT.read_bytes())
    target = current_target()
    put(BASE / "ORIGINAL_TARGET.md", target + "\n")
    own_records = [
        json.loads(line) for line in (MEM / "big_decisions.jsonl").read_text(
            encoding="utf-8-sig").splitlines() if line.strip()
    ]
    prelim = next(
        item for item in own_records
        if item.get("record", {}).get("event_type")
        == "preliminary_judgment_before_prior_proofs"
    )
    put(BASE / "PRELIMINARY_JUDGMENT.md",
        "# Native preliminary judgment, preserved before prior proofs\n\n"
        "Exact own-memory record:\n\n~~~json\n"
        + json.dumps(prelim, indent=2, ensure_ascii=False) + "\n~~~\n")
    helper = (BASE / "helper_physical_attack.md").read_text(encoding="utf-8")
    put(BASE / "helper/PROOF.md", helper)
    put(BASE / "helper/STATEMENT.md", r"""# Normalized bounded-helper statement

Fix the original \(k>0\), \(d\in S^2\). Let \(R>0\), \(D=B_R(0)\), and let
\(U=e^{ikx\cdot d}+u^s\) be its physical sound-soft field with coefficient-one
incidence and outgoing scattered field. If \(0<kR\le1/4\), then
\[
|\partial_\nu U(R\omega)|\ge \frac4{31R}>0
\quad\text{for every }\omega\in S^2.
\]
The outward normal is radial. PROOF.md contains the full proof, preceding
special-function identities, convergence arguments and diagnostic limitations.
This is a sphere-only bound, not the original uniqueness theorem. It has not
been represented as accepted by a fresh native verifier.
""")
    proof = (BASE / "PROOF.md").read_text(encoding="utf-8")
    put(BASE / "blueprint.md",
        "# C014 working blueprint — original target unresolved\n\n"
        "Terminal verdict: CHECKPOINT. The scoped derivation below awaits "
        "controller-owned fresh verification. It is not the original endpoint.\n\n"
        + proof
        + "\n# theorem thm:original-fixed-plane-target\n\n## statement\n\n"
        + target
        + "\n\n## proof\n\n"
        "Not established. The first open arrow is: the physical coefficient-one "
        "incident wave, outgoing condition, and complete admissible zero boundaries "
        "exclude the bounded phase-winding discrepancy configuration in STATEMENT.md. "
        "Neither original alternative is claimed, and no verified blueprint is created.\n")
    provenance = {
        "freeze_id": "C014_F001",
        "prepared_utc": datetime.now(timezone.utc).isoformat(),
        "problem_id": "relay001/continuation_014",
        "input_path": INPUT.relative_to(ROOT).as_posix(),
        "input_sha256": digest(INPUT),
        "RH_MODE": "RETHLAS_ONLY",
        "requested_model": "gpt-6-astra",
        "requested_reasoning_effort": "ultra",
        "effective_backend": "UNVERIFIED",
        "role_count": 2,
        "helper_count": 1,
        "history_visibility": "current full input, public primary sources, own fresh lane work",
        "prior_project_proofs_read": False,
        "preliminary_native_timestamp": prelim["timestamp_utc"],
        "python_executable_used": "C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe",
        "package_installs": 0,
        "verifier_requests_by_worker": 0,
        "verifier_owner": "controller",
        "formal_build_performed": False,
        "canonical_or_git_mutations": False,
        "controller_reported_head": "74ac3fb0516c579debce99748b570367cb86c6e8",
        "head_basis": "current supplied input; no Git action performed",
        "frozen_file_policy": "explicit stable allowlist; no live log, memory, run_status, final RESULT, or manifest self-entry"
    }
    put(BASE / "EXECUTION_PROVENANCE.json", json.dumps(provenance, indent=2) + "\n")
    paths = [BASE / name for name in FROZEN_NAMES] + [REFS / name for name in FROZEN_REFS]
    rows = [
        digest(path) + "  " + path.relative_to(ROOT).as_posix()
        for path in sorted(paths, key=lambda p: p.as_posix())
    ]
    put(BASE / "CHECKSUMS.sha256", "\n".join(rows) + "\n")


def verify():
    assert (BASE / "INPUT_SNAPSHOT.md").read_bytes() == INPUT.read_bytes()
    target = current_target()
    assert (BASE / "ORIGINAL_TARGET.md").read_text(encoding="utf-8").strip() == target
    blueprint = (BASE / "blueprint.md").read_text(encoding="utf-8")
    assert "## statement\n\n" + target + "\n\n## proof" in blueprint
    assert not (BASE / "blueprint_verified.md").exists()
    count = 0
    for row in (BASE / "CHECKSUMS.sha256").read_text(encoding="utf-8").splitlines():
        expected, relative = row.split("  ", 1)
        path = checked(ROOT / relative)
        assert path != BASE / "CHECKSUMS.sha256"
        assert not relative.startswith("logs/")
        assert not relative.startswith("memory/")
        assert path.name not in {"run_status.json", "RESULT.md"}
        assert digest(path) == expected, relative
        count += 1
    for path in BASE.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        bad = [(i, ord(c)) for i, c in enumerate(text)
               if ord(c) < 32 and c not in "\n\r\t"]
        assert not bad, (str(path), bad[:5])
    delta = json.loads((BASE / "STATE_DELTA.json").read_text(encoding="utf-8"))
    assert delta["terminal_verdict"] == "CHECKPOINT"
    assert delta["original_goal_solved"] is False
    status = json.loads((BASE / "VERIFICATION_STATUS.json").read_text(encoding="utf-8"))
    assert status["is_verifier_output"] is False
    return {
        "integrity_check": "passed",
        "mathematical_verification": "not performed",
        "frozen_files_checked": count,
        "exact_input_snapshot": True,
        "complete_original_statement_in_blueprint": True,
        "verified_blueprint_exists": False,
        "live_logs_and_manifest_self_excluded": True
    }


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "verify"
    assert mode in {"prepare", "verify"}
    if mode == "prepare":
        prepare()
    print(json.dumps(verify(), indent=2))
