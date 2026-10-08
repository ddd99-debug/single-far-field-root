from pathlib import Path
import json,hashlib,datetime
ROOT=Path(r"G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation").resolve()
OUT=ROOT/"results/c018_topology/T036"
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def rel(p): return p.relative_to(ROOT).as_posix()
def put(name,obj):
 p=OUT/name
 if p.exists(): raise RuntimeError("append-only output already exists: "+str(p))
 p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
rows=[]
for folder in ("prompt_lineage","runtime"):
 for p in sorted((OUT/folder).glob("*")):
  if p.is_file():
   rows.append(dict(path=rel(p),bytes=p.stat().st_size,sha256=sha(p),kind="visible_prompt_or_actual_request_return"))
put("PROMPT_REQUEST_RETURN_INVENTORY_001.json",dict(at=now,scope="current T036 saved visible prompts and runtime receipts only; no hidden transcript",files=rows))
roles=[]
for r in ("A","B","C"):
 s=json.loads((OUT/f"prompt_lineage/{r}_001_RETURN.json").read_text(encoding="utf-8-sig"))
 c=json.loads((OUT/f"runtime/{r}_CLOSE_001.json").read_text(encoding="utf-8-sig"))
 roles.append(dict(role=r,classification="AUTHOR",agent_id=s["return"]["agent_id"],requested_model="gpt-6-astra",requested_effort="ultra",fork_context=False,spawn_receipt=f"prompt_lineage/{r}_001_RETURN.json",close_receipt=f"runtime/{r}_CLOSE_001.json",actual_previous_status=c["return"]["previous_status"],state="normally_closed_after_completed"))
for r in ("R1","R2"):
 s=json.loads((OUT/f"runtime/{r}_SPAWN_RETURN.json").read_text(encoding="utf-8-sig"))
 roles.append(dict(role=r,classification="NONAUTHOR",agent_id=s["return"]["agent_id"],requested_model="gpt-6-astra",requested_effort="ultra",fork_context=False,spawn_receipt=f"runtime/{r}_SPAWN_RETURN.json",state="dispatched_completion_not_yet_observed"))
put("ROLE_REGISTRY_001.json",dict(at=now,stage="T036",roles=roles,backend="UNKNOWN",legacy34478="UNKNOWN_UNTOUCHED",global_queue="UNKNOWN_UNTOUCHED",goal="ROOT-reported paused; lead has not operated Goal APIs"))
requests=[]
for p in sorted((OUT/"prompt_lineage").glob("*_ARGS.json")):
 a=json.loads(p.read_text(encoding="utf-8-sig"))
 requests.append(dict(path=rel(p),sha256=sha(p),type="spawn" if "agent_type" in a else "send_input",target=a.get("target"),requested_model=a.get("model"),requested_effort=a.get("reasoning_effort")))
for r in ("R1","R2"):
 p=OUT/f"runtime/{r}_SPAWN_ARGS.json"
 requests.append(dict(path=rel(p),sha256=sha(p),type="spawn",requested_model="gpt-6-astra",requested_effort="ultra"))
put("REQUEST_RECORD_001.json",dict(at=now,requests=requests,actual_spawn_calls=len([x for x in requests if x["type"]=="spawn"]),actual_saved_send_calls=len([x for x in requests if x["type"]=="send_input"]),verification=dict(issued=0,returned=0,pending=0,status="NOT_SUBMITTED"),memory="NOT_INITIALIZED_KNOWN_DENIAL_NOT_RETRIED",formalization="NOT_FORMALIZED",hidden_backend_requests="UNKNOWN"))
sources=[]
for base in (ROOT/"data/c018_topology/T036.refs",OUT/"review_packet002"):
 for p in sorted(base.rglob("*")):
  if p.is_file(): sources.append(dict(path=rel(p),bytes=p.stat().st_size,sha256=sha(p),semantic_scope="see READ_SCOPE and independent role manifests; hash alone is not a read"))
put("SOURCE_HASH_INVENTORY_001.json",dict(at=now,files=sources))
print(json.dumps(dict(files=len(rows),roles=len(roles),saved_requests=len(requests),source_files=len(sources)),ensure_ascii=False))

