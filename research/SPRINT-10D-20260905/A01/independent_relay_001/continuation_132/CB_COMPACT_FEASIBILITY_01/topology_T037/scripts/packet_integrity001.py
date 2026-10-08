from pathlib import Path
import hashlib,json,datetime
root=Path(__file__).resolve().parents[1]
packet=root/"review_packet001"
binding=json.loads((packet/"SOURCE_BINDING.json").read_text(encoding="utf-8"))
checked=[]
for row in binding["packet_files"]:
 p=root/row["path"]; b=p.read_bytes(); h=hashlib.sha256(b).hexdigest()
 checked.append({"path":row["path"],"bytes":len(b),"sha256":h,"binding_matches":h==row["sha256"] and len(b)==row["bytes"]})
sources=[]
for row in binding["sources"]:
 p=root/row["path"]; b=p.read_bytes(); h=hashlib.sha256(b).hexdigest()
 sources.append({"path":row["path"],"sha256":h,"binding_matches":h==row["sha256"] and len(b)==row["bytes"]})
result={"at":datetime.datetime.now(datetime.timezone.utc).isoformat(),"packet_files":checked,"source_files":sources,"all_match":all(x["binding_matches"] for x in checked+sources),"meaning":"byte integrity only; not mathematical correctness"}
dst=root/"PACKET_INTEGRITY_001.json"
if dst.exists():raise RuntimeError("append-only output exists")
dst.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps({"all_match":result["all_match"],"packet_bound":len(checked),"sources_bound":len(sources)}))

