from pathlib import Path
from datetime import datetime,timezone
import json,subprocess,queue,threading,hashlib
A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z")
G=A/"runtime/verifier_gate";V=A/"native/verification"
Q=queue.Queue(); now=lambda:datetime.now(timezone.utc).isoformat()
argv=[str(G/"codex_controlled.cmd"),"app-server","--stdio","--config","model_reasoning_effort=ultra"]
p=subprocess.Popen(argv,cwd=V,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,encoding="utf8",creationflags=subprocess.CREATE_NO_WINDOW)
def read():
    for line in p.stdout:Q.put(line)
    Q.put(None)
threading.Thread(target=read,daemon=True).start()
def rpc(i,m,a):
    p.stdin.write(json.dumps({"id":i,"method":m,"params":a})+"\n");p.stdin.flush()
    while True:
        line=Q.get(timeout=30)
        if line is None:raise RuntimeError("EOF")
        v=json.loads(line)
        if v.get("id")==i:
            assert "error" not in v,v
            return v["result"]
try:
    rpc(1,"initialize",{"clientInfo":{"name":"c153_option_precedence_readonly","version":"1"},"capabilities":{"experimentalApi":True}})
    p.stdin.write('{"method":"initialized","params":{}}\n');p.stdin.flush()
    c=rpc(2,"config/read",{"cwd":str(V),"includeLayers":False})["config"]
    result={"at":now(),"argv":argv,"model_calls":0,"thread_starts":0,"read_only":True,"features":{x:c.get("features",{}).get(x) for x in ["multi_agent","multi_agent_v2"]},"agents_enabled":c.get("agents",{}).get("enabled"),"mcp_args":c.get("mcp_servers",{}).get("verification_agent",{}).get("args"),"mcp_cwd":c.get("mcp_servers",{}).get("verification_agent",{}).get("cwd"),"scope":"Same wrapper with an additional subcommand --config as used by native exec; compare option precedence without starting any model."}
    (G/"OPTION_PRECEDENCE_READONLY.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf8")
    print(json.dumps(result))
finally:
    p.stdin.close()
    try:
        p.wait(timeout=20)
        (G/"OPTION_PRECEDENCE_EXIT.json").write_text(json.dumps({"at":now(),"pid":p.pid,"exit_code":p.returncode,"model_calls":0})+"\n",encoding="utf8")
    except subprocess.TimeoutExpired:
        (G/"OPTION_PRECEDENCE_EXIT.json").write_text(json.dumps({"at":now(),"pid":p.pid,"status":"UNKNOWN","model_calls":0})+"\n",encoding="utf8")
(A/"runtime/producer_sources/c153_check_native_option_precedence.py").write_bytes(Path(__file__).read_bytes())
