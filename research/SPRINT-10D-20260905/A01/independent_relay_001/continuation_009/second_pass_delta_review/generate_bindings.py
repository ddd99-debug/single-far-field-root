from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

BASE=Path(r"G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001")
OUT=BASE/"continuation_009/second_pass_delta_review"
def sha(b): return hashlib.sha256(b).hexdigest()
def now(): return datetime.now(timezone.utc).isoformat()
def put(name,obj):
    p=OUT/name
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8",newline="\n")
def norm(p): return p.read_bytes().decode("utf-8-sig").replace("\r\n","\n").replace("\r","\n")
full_read=[
"verification/M2_finite_fiber_v2/proof.md",
"continuation_002/pair_level_attack/PROOF.md",
"continuation_003/countability_attack/v2/PROOF.md",
"continuation_003/countability_attack/v2/STATEMENT.md",
"continuation_005/research/native/FINITE_FIBER_TO_UNIQUENESS_TEST.md",
"continuation_005/verification/N_finite_envelopes_v1/proof.md",
"continuation_005/complex_envelope_refinement/PROOF.md",
"continuation_005/complex_envelope_refinement/STATEMENT.md",
"continuation_008/log_radius_inverse_test/FRECHET_INVERSE_COUNTERMODEL.md",
"continuation_008/third_order_attack/FINITE_ORDER_REALIZATION.md",
"continuation_008/entire_continuation_attack/PROOF.md",
"continuation_008/entire_continuation_attack/LINEAR_SCALE_DIAGNOSTIC.md",
"continuation_008/log_radius_inverse_test/PROOF.md",
]
packets=[
"continuation_008/verification/M48_finite_order_realization_and_entire_space_countertests/proof.md",
"continuation_008/verification/M49_log_radius_inverse_and_scope/proof.md",
]
records=[]
for rel in full_read+packets:
    p=BASE/rel
    b=p.read_bytes()
    records.append(dict(path=rel,absolute_path=str(p),bytes=len(b),sha256=sha(b),
      scope="complete standalone mathematical text read" if rel in full_read else
      "entire packet hashed; selected complete mathematical texts read and matched below; no whole packet/certificate recertification"))
pairs=[
(packets[0],full_read[9]),
(packets[0],full_read[10]),
(packets[0],full_read[11]),
(packets[1],full_read[12]),
(packets[1],full_read[8]),
]
embedded=[]
for pack,src in pairs:
    whole=norm(BASE/pack)
    part=norm(BASE/src).strip()
    start=whole.find(part)
    if start<0:
        raise AssertionError("Complete source not found in packet: "+src)
    embedded.append(dict(packet=pack,source=src,
       normalization="UTF-8-sig decode, CRLF/CR to LF; strip only source outer whitespace",
       normalized_source_sha256=sha(part.encode()),
       exact_contiguous_match=True,
       first_line=whole.count("\n",0,start)+1,
       last_line=whole.count("\n",0,start+len(part))+1,
       occurrences=whole.count(part)))
put("EMBEDDED_SOURCE_BINDING.json",dict(checked_utc=now(),status="ALL_FIVE_COMPLETE_TEXTS_MATCH",records=embedded))
checks=[]
for mf in ["INITIAL_SNAPSHOT.json","FORMAL_INITIAL_SNAPSHOT.json"]:
    init=json.loads((OUT/mf).read_text(encoding="utf-8-sig"))
    src=Path(init["source_path"])
    snap=Path(init["snapshot_path"])
    b=src.read_bytes()
    sb=snap.read_bytes()
    rec=dict(checked_utc=now(),source_path=str(src),snapshot_path=str(snap),
      snapshot_sha256=sha(sb),current_source_sha256=sha(b),
      current_source_bytes=len(b),
      current_source_last_write_utc=datetime.fromtimestamp(src.stat().st_mtime,timezone.utc).isoformat(),
      exact_bytes_equal=(b==sb),final_native_status="not queried; this is a read-time check only")
    checks.append(rec)
    records.append(dict(path=str(snap.relative_to(BASE)),absolute_path=str(snap),
        bytes=len(sb),sha256=sha(sb),scope="complete native mathematical snapshot read"))
put("FINAL_SOURCE_CHECK.json",dict(checked_utc=now(),records=checks))
put("SOURCE_MANIFEST.json",dict(created_utc=now(),
    compared_set_only=True, no_native_verdict_as_premise=True,
    no_external_paper_reread=True,
    records=records))
if not all(r["exact_bytes_equal"] for r in checks):
    raise AssertionError("Native source changed; keep snapshots and update review before freezing")
files=[]
for p in sorted(OUT.iterdir()):
    if p.is_file() and p.name!="FREEZE_MANIFEST.json":
        b=p.read_bytes()
        files.append(dict(path=p.name,bytes=len(b),sha256=sha(b)))
put("FREEZE_MANIFEST.json",dict(frozen_utc=now(),
  status="BOUNDED_COMPARISON_COMPLETE_NOT_NATIVE_VERIFICATION",
  no_original_goal_resolution=True,
  source_snapshot_scope="both source files unchanged at FINAL_SOURCE_CHECK timestamps; no claim about later native updates",
  files=files))
print(json.dumps(dict(status="COMPLETE",full_read_sources=len(full_read),embedded_matches=len(embedded),
    native_snapshots_unchanged=all(r["exact_bytes_equal"] for r in checks),
    deliverables=[r for r in files if r["path"] in {"DELTA_REVIEW.md","FORMAL_EXTENSION_COMPARISON.md","HILBERT_COUNTERTEST_AUDIT.md","SOURCE_MANIFEST.json"}],
    freeze_manifest_sha256=sha((OUT/"FREEZE_MANIFEST.json").read_bytes())),indent=2))

