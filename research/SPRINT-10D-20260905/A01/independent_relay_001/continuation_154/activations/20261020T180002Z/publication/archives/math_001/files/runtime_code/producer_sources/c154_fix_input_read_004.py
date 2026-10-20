from pathlib import Path
import base64, hashlib, importlib.util, json, re
from datetime import datetime, timezone
root = Path("G:/RH_A01_20260908_001")
cache = root / "C154_INPUT_READ_20261020T180002Z"
ref = "06af0dcbfe05d9e0a6b48e58abb71d6720087401"
prefix = "prompts/RETHLAS_C154_MIDDLE_FREQUENCY_SOURCE_20261021"
helper = root / "publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z/publication/archive_nonmodel_002.py"
spec = importlib.util.spec_from_file_location("read_channel", helper)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.WRITE = False; m.OP = cache / "github_get_logs"
bindings = []
def getdir(path):
    for row in m.api("contents/" + path + "?ref=" + ref):
        if row["type"] == "dir":
            getdir(row["path"]); continue
        assert row["type"] == "file"
        relative = row["path"][len(prefix)+1:]
        local = cache / relative
        raw = local.read_bytes() if local.exists() else None
        if raw is None or m.blob(raw) != row["sha"]:
            raw = base64.b64decode(m.api("git/blobs/" + row["sha"])["content"])
            assert m.blob(raw) == row["sha"]
            assert not local.exists(), "Existing input differs; preserve and stop"
            local.parent.mkdir(parents=True, exist_ok=True); local.write_bytes(raw)
        bindings.append({"path": row["path"], "local": relative, "commit": ref, **m.fingerprint(raw)})
getdir(prefix)
checks = []
for line in (cache / "CHECKSUMS.sha256").read_text(encoding="utf-8-sig").splitlines():
    if not line.strip() or line.startswith("#"): continue
    match = re.fullmatch(r"([0-9a-fA-F]{64})\s+\*?(.+)", line)
    assert match, line
    name = match[2].strip()
    actual = m.sha((cache/name).read_bytes())
    checks.append({"name": name, "expected": match[1].lower(), "actual": actual, "equal": actual==match[1].lower()})
assert all(x["equal"] for x in checks)
refs = m.api("git/matching-refs/heads/author/")
matches = [x for x in refs if re.search(r"c(?:15[4-9]|1[6-9]\d|[2-9]\d\d)(?:-|/|$)", x["ref"], re.I)]
oldhead = m.api("git/ref/heads/author/rethlas-c153-physical-high-frequency-20261020")["object"]["sha"]
out = {"at": datetime.now(timezone.utc).isoformat(), "files": bindings, "checks": checks,
       "author_branch_C154_or_successor_matches": matches, "C153_live_head": oldhead,
       "remote_mutations": 0, "tool_corrections": [
           "001 required a private operation log directory; no remote mutation",
           "002 encountered a directory; no remote mutation",
           "003 checksum path flattening failed; recursive fixed-directory read completed by 004"]}
(cache/"INPUT_READBACK.json").write_text(json.dumps(out, ensure_ascii=False, indent=2)+"\n",encoding="utf8")
print(json.dumps({"files": len(bindings), "checks":len(checks), "all_equal":True,
                  "C154_successor_refs":matches,"C153_live_head":oldhead},ensure_ascii=False))
