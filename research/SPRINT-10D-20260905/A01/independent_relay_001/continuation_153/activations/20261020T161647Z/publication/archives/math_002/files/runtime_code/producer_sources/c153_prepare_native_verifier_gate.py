"""Prepare a byte-identical, activation-local native verifier and inspect its
documented per-invocation tool controls. This script makes no model request."""
from pathlib import Path
from datetime import datetime,timezone
import shutil,json,hashlib,subprocess,threading,queue,os
A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z")
S=Path("C:/Users/dell/src/Rethlas/agents/verification")
V=A/"native/verification"
assert not V.exists(),"Prepared verifier must be reconciled, not replaced"
V.mkdir()
rows=[]
for name in ["AGENTS.md","api","mcp","schemas",".agents",".codex"]:
 src=S/name;dst=V/name
 if src.is_dir():
  shutil.copytree(src,dst,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
 else:shutil.copyfile(src,dst)
for f in sorted(V.rglob("*")):
 if f.is_file():
  rel=f.relative_to(V);s=S/rel
  assert f.read_bytes()==s.read_bytes()
  rows.append({"path":rel.as_posix(),"bytes":f.stat().st_size,"sha256":hashlib.sha256(f.read_bytes()).hexdigest()})
gate=A/"runtime/verifier_gate";gate.mkdir()
(gate/"NATIVE_IMPLEMENTATION_BINDING.json").write_text(json.dumps({"at":datetime.now(timezone.utc).isoformat(),"source":str(S),"isolated_workspace":str(V),"all_copied_bytes_identical":True,"files":rows},indent=2)+"\n",encoding="utf8")
exe="C:/Users/dell/AppData/Local/OpenAI/Codex/bin/896a0166b774037a/codex.exe"
args=["--disable","multi_agent","--disable","multi_agent_v2","-c","agents.enabled=false",
      "-c",'service_tier="priority"',
      "-c","mcp_servers.verification_agent.args="+json.dumps([str(V/"mcp/server.py").replace("\\","/")]),
      "-c","mcp_servers.verification_agent.cwd="+json.dumps(str(V/".codex").replace("\\","/"))]
# Only static local paths/settings occur here. Actual proof bytes pass through
# stdin under the unchanged upstream native implementation.
def cmdquote(x):
 if any(c in x for c in "&|<>^%\r\n"):raise ValueError("Unsafe static wrapper argument")
 return '"'+x.replace('"','\\"')+'"'
wrapper=gate/"codex_controlled.cmd"
wrapper.write_text('@echo off\n'+cmdquote(exe)+" "+" ".join(cmdquote(x) for x in args)+" %*\n",encoding="utf8")
q=queue.Queue()
p=subprocess.Popen([str(wrapper),"app-server","--stdio"],cwd=V,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,encoding="utf8",creationflags=subprocess.CREATE_NO_WINDOW)
def rd():
 for line in p.stdout:q.put(line)
 q.put(None)
threading.Thread(target=rd,daemon=True).start()
def rpc(i,m,params):
 p.stdin.write(json.dumps({"id":i,"method":m,"params":params})+"\n");p.stdin.flush()
 while True:
  line=q.get(timeout=30)
  if line is None:raise RuntimeError("Preflight server EOF")
  v=json.loads(line)
  if v.get("id")==i:
   if "error" in v:raise RuntimeError(str(v["error"]))
   return v["result"]
try:
 rpc(1,"initialize",{"clientInfo":{"name":"c153_native_verifier_gate","version":"1"},"capabilities":{"experimentalApi":True}})
 p.stdin.write(json.dumps({"method":"initialized","params":{}})+"\n");p.stdin.flush()
 cfg=rpc(2,"config/read",{"cwd":str(V),"includeLayers":False})["config"]
 evidence={"at":datetime.now(timezone.utc).isoformat(),"model_requests":0,"thread_starts":0,
           "wrapper":str(wrapper),"wrapper_sha256":hashlib.sha256(wrapper.read_bytes()).hexdigest(),
           "actual_binary":exe,"actual_binary_sha256":hashlib.sha256(Path(exe).read_bytes()).hexdigest(),
           "features":{k:cfg.get("features",{}).get(k) for k in ("multi_agent","multi_agent_v2")},
           "agents_enabled":cfg.get("agents",{}).get("enabled"),
           "model":cfg.get("model"),"effort":cfg.get("model_reasoning_effort"),"service_tier":cfg.get("service_tier"),
           "mcp_args":cfg.get("mcp_servers",{}).get("verification_agent",{}).get("args"),
           "mcp_cwd":cfg.get("mcp_servers",{}).get("verification_agent",{}).get("cwd"),
           "native_CODEX_BIN_supported_by_source":True,
           "shared_configuration_changed":False}
 assert evidence["features"]=={"multi_agent":False,"multi_agent_v2":False}
 assert evidence["agents_enabled"] is False
 assert evidence["model"]=="gpt-6-astra" and evidence["effort"]=="ultra"
 assert evidence["service_tier"]=="priority"
 assert evidence["mcp_args"]==[str(V/"mcp/server.py").replace("\\","/")]
 assert evidence["mcp_cwd"]==str(V/".codex").replace("\\","/")
 (gate/"EFFECTIVE_NATIVE_CAPABILITY_GATE.json").write_text(json.dumps(evidence,indent=2)+"\n",encoding="utf8")
 print(json.dumps(evidence))
finally:
 p.stdin.close()
 try:
  p.wait(timeout=20)
  (gate/"PREFLIGHT_EXIT.json").write_text(json.dumps({"at":datetime.now(timezone.utc).isoformat(),"pid":p.pid,"exit_code":p.returncode,"model_requests":0})+"\n",encoding="utf8")
 except subprocess.TimeoutExpired:
  (gate/"PREFLIGHT_EXIT.json").write_text(json.dumps({"at":datetime.now(timezone.utc).isoformat(),"pid":p.pid,"status":"UNKNOWN","model_requests":0})+"\n",encoding="utf8")
