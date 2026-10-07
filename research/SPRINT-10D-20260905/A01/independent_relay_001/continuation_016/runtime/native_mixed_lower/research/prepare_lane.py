"""Lane-local source binding, exact source adaptation, and evidence structure audit."""
from pathlib import Path
import json, hashlib, difflib, datetime
from fractions import Fraction
ROOT=Path.cwd()
PID="relay001/continuation_016_mixed_lower"
REF=ROOT/"data"/(PID+".refs")
OUT=ROOT/"results"/PID
LOG=ROOT/"logs"/PID
OUT.mkdir(parents=True,exist_ok=True); LOG.mkdir(parents=True,exist_ok=True)
ARC=OUT/"archive"; ARC.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def save(path,raw):
    if path.exists(): raise FileExistsError(path)
    path.write_bytes(raw)
binding=json.loads((REF/"REFS_BINDINGS.json").read_text(encoding="utf-8"))
checks=[]
for line in (REF/"CHECKSUMS.sha256").read_text().splitlines():
    digest,rel=line.split(None,1); rel=rel.strip()
    path=(REF/rel).resolve()
    assert path.is_relative_to(REF.resolve())
    raw=path.read_bytes()
    assert sha(raw)==digest,(rel,sha(raw),digest)
    checks.append({"path":str(path.relative_to(ROOT)),"bytes":len(raw),"sha256":digest})
# Read every JSON evidence value, validate endpoint structures without treating labels as premises.
evidence=[]
for rel in ("complex_evidence/block_02_certificate.json","original_evidence/block_02_certificate.json","original_evidence/radial_head_check.json","complex_evidence/radial_interval_tests.json"):
    data=json.loads((REF/rel).read_text(encoding="utf-8"))
    if "blocks" in data:
        scale=int(data["arithmetic_scale"])
        assert int(data["computed_inverse_bound_numerator"])<13*scale
        nr=0
        for block in data["blocks"]:
            assert len(block["degrees"])==len(block["pivots"])==len(block["multipliers"])==len(block["inverse_row_bound_numerators"])
            for z in block["pivots"]+block["multipliers"]:
                for lo,hi in z: assert int(lo)<=int(hi)
            for num in block["inverse_row_bound_numerators"]: assert 0<int(num)<13*scale
            nr+=len(block["degrees"])
        assert Fraction(*map(int,data["tail_exact_rational"]))<Fraction(1,10**100)
        evidence.append({"path":rel,"degree_rows_read":nr,"inverse_bound_numerator":data["computed_inverse_bound_numerator"],"interpretation":"Structure and exact recorded rational inequalities checked; fresh arithmetic execution supplies independent finite evidence."})
    elif "rows" in data:
        for row in data["rows"]:
            for key in ("y_a","y_b","Q"):
                lo,hi=map(int,row[key]); assert lo<=hi
            lo,hi=map(int,row["y_a"]); assert lo>0 or hi<0
        evidence.append({"path":rel,"degree_rows_read":len(data["rows"]),"interpretation":"Every inner divisor interval excludes zero; analytic low-divisor proof independently available."})
    else: evidence.append({"path":rel,"samples_read":len(data["tests"]),"interpretation":"Conditional analytic-theorem instantiations, not a uniform-domain proof."})
orig=(REF/"original_code/certify_blocks.py").read_bytes()
comp=(REF/"complex_code/certify_blocks.py").read_bytes()
diff="".join(difflib.unified_diff(orig.decode().splitlines(True),comp.decode().splitlines(True),fromfile="staged_original",tofile="staged_complex"))
save(ARC/"staged_certificate_difference.diff",diff.encode())
assert orig.replace(b"continuation_016_signed_transform",b"continuation_016_complex_order")==comp
adaptations=[]
for rel in ("complex_code/certify_blocks.py","original_code/quadratic_base.py","original_code/transform_checks.py","original_code/reduction_checks.py"):
    raw=(REF/rel).read_bytes()
    old=b"continuation_016_complex_order" if rel.startswith("complex_code") else b"continuation_016_signed_transform"
    assert raw.count(old)==1,(rel,raw.count(old))
    new=raw.replace(old,b"continuation_016_mixed_lower")
    name=Path(rel).name
    save(ARC/(name+".original"),raw)
    save(OUT/name,new)
    delta="".join(difflib.unified_diff(raw.decode().splitlines(True),new.decode().splitlines(True),fromfile=rel,tofile=name))
    save(ARC/(name+".diff"),delta.encode())
    adaptations.append({"staged":rel,"original_sha256":sha(raw),"executed":str((OUT/name).relative_to(ROOT)),"adapted_sha256":sha(new),"replacement_count":1,"change":"output destination only; mathematics and numerical logic unchanged"})
report={"timestamp_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"complete_manifest_loaded":True,"bound_files":checks,"evidence_read":evidence,"adaptations":adaptations,"original_source_paths_followed":False}
save(LOG/"source_binding_and_adaptation.json",(json.dumps(report,indent=2)+"\n").encode())
print(json.dumps({"timestamp_utc":report["timestamp_utc"],"bound_files":len(checks),"evidence":evidence,"adaptations":adaptations},indent=2))

