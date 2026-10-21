"""Prepare an unchanged native verifier; inspect its fully assembled CLI controls."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil, subprocess

A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_156/activations/20261021T012247Z")
S=Path("C:/Users/dell/src/Rethlas/agents/verification")
V=A/"native/verification";gate=A/"runtime/verifier_gate"
assert not V.exists()
V.mkdir();gate.mkdir()
rows=[]
for name in ("AGENTS.md","api","mcp","schemas",".agents",".codex"):
    s=S/name;d=V/name
    if s.is_dir():shutil.copytree(s,d,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
    else:shutil.copyfile(s,d)
for p in V.rglob("*"):
    if p.is_file():
        b=p.read_bytes();assert b==(S/p.relative_to(V)).read_bytes()
        rows.append({"path":p.relative_to(V).as_posix(),"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()})
(gate/"NATIVE_IMPLEMENTATION_BINDING.json").write_text(json.dumps({
    "at":datetime.now(timezone.utc).isoformat(),"files":rows,"all_copied_bytes_identical":True,
    "source":str(S),"isolated_workspace":str(V),"shared_implementation_modified":False},indent=2)+"\n",encoding="utf8")
bridge=r'''from pathlib import Path
from datetime import datetime,timezone
import json,sys,subprocess,threading,queue,hashlib,os,time
G=Path(__file__).resolve().parent;A=G.parents[1];V=A/"native/verification"
EXE="C:/Users/dell/AppData/Local/OpenAI/Codex/bin/896a0166b774037a/codex.exe"
now=lambda:datetime.now(timezone.utc).isoformat()
def save(p,v):
 t=p.with_suffix(p.suffix+".tmp");t.write_text(json.dumps(v,indent=2)+"\n",encoding="utf8");os.replace(t,p)
def final_command(native_args):
 assert native_args[0]=="exec" and native_args[-1]=="-"
 assert native_args[native_args.index("-C")+1]==str(V)
 assert native_args[native_args.index("-m")+1]=="gpt-6-astra"
 controls=["--disable","multi_agent","--disable","multi_agent_v2",
  "-c","agents.enabled=false",
  "-c",'service_tier="priority"',
  "-c","mcp_servers.verification_agent.args="+json.dumps([str(V/"mcp/server.py").replace("\\","/")]),
  "-c","mcp_servers.verification_agent.cwd="+json.dumps(str(V/".codex").replace("\\","/"))]
 # All config values are in the same exec-subcommand vector, after native builder additions.
 return [EXE]+[a for a in native_args[:-1] if a != "--dangerously-bypass-approvals-and-sandbox"]+controls+["-"]
def read_gate(final,label):
 args=final[2:];settings=[];i=0
 while i<len(args):
  if args[i] in ("-c","--config","--disable","--enable"):
   settings.extend(args[i:i+2]);i+=2
  else:i+=1
 probe=[EXE,"app-server","--stdio"]+settings
 p=subprocess.Popen(probe,cwd=V,stdin=subprocess.PIPE,stdout=subprocess.PIPE,
  stderr=subprocess.DEVNULL,text=True,encoding="utf8",creationflags=subprocess.CREATE_NO_WINDOW)
 q=queue.Queue()
 def read():
  for line in p.stdout:q.put(line)
  q.put(None)
 threading.Thread(target=read,daemon=True).start()
 def rpc(n,method,params):
  p.stdin.write(json.dumps({"id":n,"method":method,"params":params})+"\n");p.stdin.flush()
  end=time.monotonic()+30
  while time.monotonic()<end:
   try:line=q.get(timeout=.2)
   except queue.Empty:continue
   assert line is not None,"probe EOF"
   r=json.loads(line)
   if r.get("id")==n:
    assert "error" not in r,r["error"];return r["result"]
  raise TimeoutError("effective config probe")
 try:
  rpc(1,"initialize",{"clientInfo":{"name":"c156_final_native_config_gate","version":"1"},"capabilities":{"experimentalApi":True}})
  p.stdin.write('{"method":"initialized","params":{}}\n');p.stdin.flush()
  c=rpc(2,"config/read",{"cwd":str(V),"includeLayers":False})["config"]
  value={"at":now(),"final_native_argv":final,"read_only_probe_argv":probe,
   "same_complete_config_vector":True,"features":{k:c.get("features",{}).get(k) for k in ("multi_agent","multi_agent_v2")},
   "agents_enabled":c.get("agents",{}).get("enabled"),"model":c.get("model"),
   "effort":c.get("model_reasoning_effort"),"service_tier":c.get("service_tier"),
   "mcp_args":c.get("mcp_servers",{}).get("verification_agent",{}).get("args"),
   "mcp_cwd":c.get("mcp_servers",{}).get("verification_agent",{}).get("cwd"),
   "model_requests_in_probe":0,"backend_attestation":"UNKNOWN",
   "binary_sha256":hashlib.sha256(Path(EXE).read_bytes()).hexdigest(),
   "shared_config_changed":False,"removed_native_builder_bypass_flag":True,"permission_override_added":False}
  save(G/(label+".json"),value)
  assert value["features"]=={"multi_agent":False,"multi_agent_v2":False}
  assert value["agents_enabled"] is False
  assert value["model"]=="gpt-6-astra" and value["effort"]=="ultra"
  assert value["service_tier"]=="priority"
  assert value["mcp_args"]==[str(V/"mcp/server.py").replace("\\","/")]
  assert value["mcp_cwd"]==str(V/".codex").replace("\\","/")
  return value
 finally:
  p.stdin.close()
  p.wait(timeout=20)
  save(G/(label+"_PROBE_EXIT.json"),{"at":now(),"pid":p.pid,"exit_code":p.returncode,"model_requests":0})
if __name__=="__main__":
 native_args=sys.argv[1:]
 final=final_command(native_args)
 K=json.loads((A/"RUN_CONTRACT.json").read_bytes())
 assert datetime.now(timezone.utc)<datetime.fromisoformat(K["hard_end_utc"])
 assert not (A/"runtime/STOP_NOW.json").exists()
 registry=json.loads((A/"runtime/ROLE_REGISTRY.json").read_bytes())
 assert registry["native_verifications_inflight"]==1
 assert all(r["state"] in ("completed","stopped","not_started") for r in registry["roles"] if r["role"]=="author")
 read_gate(final,"ACTUAL_FINAL_NATIVE_CAPABILITY")
 save(G/"ACTUAL_NATIVE_ARGV.json",{"at":now(),"native_builder_args":native_args,"final_argv":final,"capability_gate_passed":True})
 raise SystemExit(subprocess.call(final,cwd=V))
'''
(gate/"native_cli_bridge.py").write_text(bridge,encoding="utf8")
py="C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"
wrapper=gate/"codex_controlled.cmd"
wrapper.write_text('@echo off\n"'+py+'" "'+str(gate/"native_cli_bridge.py")+'" %*\n',encoding="utf8")
# Run the actual unmodified builder in its installed interpreter; import bridge but do not execute a model.
probe=r'''from pathlib import Path
import importlib.util, json, os
G=Path(__file__).resolve().parent; A=G.parents[1];V=A/"native/verification"
os.environ["CODEX_BIN"]=str(G/"codex_controlled.cmd")
os.environ["CODEX_MODEL"]="gpt-6-astra";os.environ["CODEX_REASONING_EFFORT"]="ultra"
def load(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
n=load("native_api",V/"api/server.py")
b=load("controlled_bridge",G/"native_cli_bridge.py")
argv=n.build_codex_command("PRE_DISPATCH_CONFIG_ONLY","not submitted","not submitted")
assert argv[0]==str(G/"codex_controlled.cmd")
final=b.final_command(argv[1:])
result=b.read_gate(final,"FINAL_BUILDER_CAPABILITY_GATE")
b.save(G/"EXACT_BUILDER_BINDING.json",{"native_builder_argv":argv,"final_argv":final,
 "api_sha256":b.hashlib.sha256((V/"api/server.py").read_bytes()).hexdigest(),
 "bridge_sha256":b.hashlib.sha256((G/"native_cli_bridge.py").read_bytes()).hexdigest(),
 "namespace":str(V),"model_calls":0})
print(json.dumps(result))
'''
(gate/"probe_final_builder.py").write_text(probe,encoding="utf8")
vp=str(S/".venv-win/Scripts/python.exe")
r=subprocess.run([vp,"-X","utf8","-B",str(gate/"probe_final_builder.py")],
                 capture_output=True,text=True,encoding="utf8")
(gate/"PRE_DISPATCH_GATE_STDOUT.txt").write_text(r.stdout,encoding="utf8")
(gate/"PRE_DISPATCH_GATE_STDERR.txt").write_text(r.stderr,encoding="utf8")
assert r.returncode==0,r.stderr
print(r.stdout)

