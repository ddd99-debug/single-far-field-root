"""Read-only final Goal observation via the already used native app-server API.
No thread start/resume, turn, Goal mutation, model request or private transcript read.
"""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, subprocess, threading, queue, time, os
from hard_stop_watchdog import process_time
A=Path(__file__).resolve().parents[1]
out=A/"runtime/OLD_GOAL_FINAL_READONLY.json"
assert not out.exists(), "Already observed; do not overwrite"
contract=json.loads((A/"RUN_CONTRACT.json").read_bytes())
tid=contract["old_topology_goal"]
argv=["C:/Users/dell/AppData/Local/OpenAI/Codex/bin/e78bad9887fa50cf/codex.exe","app-server","--stdio"]
proc=subprocess.Popen(argv,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,encoding="utf-8",creationflags=subprocess.CREATE_NO_WINDOW)
events=queue.Queue()
def reader():
    for line in proc.stdout: events.put(line)
    events.put(None)
threading.Thread(target=reader,daemon=True).start()
seq=0
def send(x):
    proc.stdin.write(json.dumps(x)+"\n"); proc.stdin.flush()
def rpc(method,params):
    global seq
    seq+=1; ident=seq
    send({"id":ident,"method":method,"params":params})
    end=time.monotonic()+15
    while time.monotonic()<end:
        try: line=events.get(timeout=.2)
        except queue.Empty: continue
        if line is None: raise RuntimeError("native read-only app-server EOF")
        v=json.loads(line)
        if v.get("id")==ident and ("result" in v or "error" in v):
            if "error" in v: raise RuntimeError("supported read rejected: "+str(v["error"]))
            return v["result"]
        if "id" in v and v.get("method"):
            send({"id":v["id"],"error":{"code":-32601,"message":"Read-only observation; unsupported client request declined"}})
    raise RuntimeError("bounded read-only RPC timeout")
record={"activation":contract["run_id"],"thread_id":tid,"pid":proc.pid,"process_creation_100ns":process_time(proc.pid),"methods":["initialize","thread/goal/get"],"model_calls":0,"goal_mutations":0,"thread_mutations":0,"private_transcript_read":False}
try:
    rpc("initialize",{"clientInfo":{"name":"c148_final_readonly_goal_observation","version":"1.0"},"capabilities":{"experimentalApi":True}})
    send({"method":"initialized","params":{}})
    r=rpc("thread/goal/get",{"threadId":tid})
    g=r.get("goal") or {}
    record.update({"observation":"OBSERVED","at":datetime.now(timezone.utc).isoformat(),"goal_status":g.get("status","UNKNOWN"),"goal_metadata":{k:g.get(k) for k in ("createdAt","updatedAt","tokensUsed")},"objective_sha256":hashlib.sha256(g.get("objective","").encode()).hexdigest()})
except Exception as e:
    record.update({"observation":"UNKNOWN","at":datetime.now(timezone.utc).isoformat(),"error":str(e),"no_retry_or_bypass":True})
finally:
    try: proc.stdin.close()
    except Exception: pass
    try: record["read_process_exit_code"]=proc.wait(timeout=5)
    except subprocess.TimeoutExpired:
        proc.terminate()
        try: record["read_process_exit_code"]=proc.wait(timeout=5)
        except subprocess.TimeoutExpired: record["read_process_exit_code"]="UNKNOWN"
        record["bounded_own_read_process_termination"]=True
    record["read_process_still_alive"]=proc.poll() is None
    out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps(record,ensure_ascii=False))

