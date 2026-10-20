from pathlib import Path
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
  rpc(1,"initialize",{"clientInfo":{"name":"c155_final_native_config_gate","version":"1"},"capabilities":{"experimentalApi":True}})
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
