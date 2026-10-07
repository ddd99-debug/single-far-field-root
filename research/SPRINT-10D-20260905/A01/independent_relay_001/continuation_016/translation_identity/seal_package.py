"""One-shot create-exclusive byte seal; no solver or diagnostic replay."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, sys

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
OUT = Path(__file__).resolve().parent
assert OUT.name == "translation_identity"
RELAY = OUT.parent.parent

def meta(path):
    raw = path.read_bytes()
    return {"bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}

def write(name, raw):
    with (OUT/name).open("xb") as stream: stream.write(raw)

source = RELAY/"continuation_016/two_ball_normal_zero/two_ball.py"
observed = {"bytes":4613,"sha256":"73fbedf7fbca71e270a35ca615d5ff6c61c70b475f22d1c1a7e4fdb9e8e16f00"}
binding = {"format":"c016-translation-context-observation-v1",
    "source_relative_to_relay":source.relative_to(RELAY).as_posix(),
    "read_observation":observed,"seal_time_observation":meta(source),
    "source_unchanged_since_hash_observation":meta(source)==observed,
    "scope":"Context read only; not a source freeze, diagnostic execution or root-finder audit"}
write("SOURCE_BINDING.json",(json.dumps(binding,indent=2)+"\n").encode("utf-8"))
diag=json.loads((OUT/"DIAGNOSTIC.json").read_bytes())
assert diag["case_count"]==len(diag["records"])==378
assert max(r["T_abs_difference"] for r in diag["records"])==diag["max_T_abs_difference"]
assert max(r["normal_abs_difference"] for r in diag["records"])==diag["max_normal_abs_difference"]
files=[]
for path in sorted(OUT.iterdir(),key=lambda p:p.name):
    assert path.is_file(),path
    raw=path.read_bytes()
    raw.decode("utf-8",errors="strict")
    assert len(raw)<=524288,path
    files.append({"path":path.name,**meta(path)})
manifest={"format":"c016-translation-identity-seal-v1","created_at_utc":datetime.now(timezone.utc).isoformat(),
    "files":files,"scope":"Original exact proof, finite diagnostics and provenance; no infinite operator or physical root certificate"}
write("MANIFEST.json",(json.dumps(manifest,indent=2)+"\n").encode("utf-8"))
checks=files+[{"path":"MANIFEST.json",**meta(OUT/"MANIFEST.json")}]
write("CHECKSUMS.sha256","".join(f"{r['sha256']}  {r['path']}\n" for r in checks).encode("ascii"))
for row in files:
    assert meta(OUT/row["path"])=={k:row[k] for k in ("bytes","sha256")}
print(json.dumps({"bound_files":len(files),"manifest":meta(OUT/"MANIFEST.json"),
    "statement":meta(OUT/"STATEMENT.md"),"proof":meta(OUT/"PROOF.md"),
    "diagnostic_code":meta(OUT/"diagnostic.py"),"diagnostic_output":meta(OUT/"DIAGNOSTIC.json"),
    "source_context_unchanged":binding["source_unchanged_since_hash_observation"]},indent=2))
