from pathlib import Path
import base64, hashlib, importlib.util, json, re
from datetime import datetime, timezone

root = Path("G:/RH_A01_20260908_001")
boot = root / "C154_BOOTSTRAP_20261020T180002Z.json"
cache = root / "C154_INPUT_READ_20261020T180002Z"
cache.mkdir(exist_ok=True)
ref = "06af0dcbfe05d9e0a6b48e58abb71d6720087401"
prefix = "prompts/RETHLAS_C154_MIDDLE_FREQUENCY_SOURCE_20261021"
helper = root / "publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z/publication/archive_nonmodel_002.py"
spec = importlib.util.spec_from_file_location("c153_readonly_channel", helper)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.WRITE = False
m.OP = cache / 'github_get_logs'
m.OP.mkdir(exist_ok=True)
now = lambda: datetime.now(timezone.utc).isoformat()
rows = m.api("contents/" + prefix + "?ref=" + ref)
bindings = []
for row in rows:
    if row["type"] != "file": continue
    obj = m.api("git/blobs/" + row["sha"])
    raw = base64.b64decode(obj["content"])
    assert hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == row["sha"]
    (cache / row["name"]).write_bytes(raw)
    bindings.append({"path": row["path"], "commit": ref, "bytes": len(raw),
                     "sha256": hashlib.sha256(raw).hexdigest(), "git_blob_sha1": row["sha"]})
checks = []
for line in (cache / "CHECKSUMS.sha256").read_text(encoding="utf-8-sig").splitlines():
    if not line.strip() or line.startswith("#"): continue
    match = re.fullmatch(r"([0-9a-fA-F]{64})\s+\*?(.+)", line)
    assert match, line
    name = match[2].strip()
    path = cache / Path(name).name
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    checks.append({"name": name, "expected": match[1].lower(), "actual": actual,
                   "equal": actual == match[1].lower()})
assert all(x["equal"] for x in checks)
refs = m.api("git/matching-refs/heads/author/")
matches = [x for x in refs if re.search(r"c(?:15[4-9]|1[6-9]\d|[2-9]\d\d)(?:-|/|$)", x["ref"], re.I)]
out = {"at": now(), "bootstrap_clock": json.loads(boot.read_text(encoding="utf-8-sig")),
       "files": bindings, "checks": checks,
       "author_branch_C154_or_successor_matches": matches,
       "read_only_remote": True, "remote_mutations": 0}
(cache / "INPUT_READBACK.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
print(json.dumps({"cache": str(cache), "files": bindings, "checksum_count": len(checks),
                  "C154_successor_refs": matches}, ensure_ascii=False))
