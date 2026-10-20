"""One read-only app-server client; no turn, resume, goal mutation or model call."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, os, queue, subprocess, threading, time
from hard_stop_watchdog import process_time

A = Path(__file__).resolve().parents[1]
K = json.loads((A / "RUN_CONTRACT.json").read_bytes())
D = A / "runtime/final_readonly_terminal"
D.mkdir(exist_ok=False)
now = lambda: datetime.now(timezone.utc).isoformat()

def save(name, value):
    path = D / name
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, indent=2) + "\n", encoding="utf8")
    os.replace(temp, path)

argv = [
    "C:/Users/dell/AppData/Local/OpenAI/Codex/bin/896a0166b774037a/codex.exe",
    "app-server", "--stdio",
]
p = subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                     stderr=subprocess.DEVNULL, text=True, encoding="utf8",
                     cwd=K["native_workspace"])
save("PROCESS_START.json", {
    "at": now(), "pid": p.pid, "creation_time_100ns": process_time(p.pid),
    "activation_id": K["run_id"], "only_readonly_rpc": True, "model_calls": 0,
})
messages = queue.Queue()
def reader():
    for line in p.stdout:
        messages.put(line)
    messages.put(None)
threading.Thread(target=reader, daemon=True).start()
serial = 0
def rpc(method, params):
    global serial
    serial += 1
    ident = serial
    p.stdin.write(json.dumps({"id": ident, "method": method, "params": params}) + "\n")
    p.stdin.flush()
    end = time.monotonic() + 45
    while time.monotonic() < end:
        try:
            line = messages.get(timeout=0.2)
        except queue.Empty:
            continue
        if line is None:
            raise RuntimeError("Read-only client EOF")
        event = json.loads(line)
        if event.get("id") == ident and ("result" in event or "error" in event):
            if "error" in event:
                raise RuntimeError(json.dumps(event["error"]))
            return event["result"]
    raise RuntimeError("Read-only RPC timeout: " + method)

try:
    rpc("initialize", {"clientInfo": {"name": "c153_readonly_terminal", "version": "1.0"},
                       "capabilities": {"experimentalApi": True}})
    p.stdin.write(json.dumps({"method": "initialized", "params": {}}) + "\n")
    p.stdin.flush()
    old = rpc("thread/goal/get", {"threadId": K["old_topology_goal"]})
    goal = old.get("goal", {})
    save("OLD_GOAL_READONLY.json", {
        "at": now(), "thread_id": K["old_topology_goal"],
        **{key: goal.get(key) for key in ("status", "createdAt", "updatedAt", "tokensUsed")},
        "objective_sha256": hashlib.sha256(goal.get("objective", "").encode()).hexdigest(),
        "mutation_requested": False,
    })
    reg = json.loads((A / "runtime/ROLE_REGISTRY.json").read_bytes())
    author = next(r for r in reg["roles"] if r["role"] == "author")
    state = rpc("thread/read", {"threadId": author["thread_id"], "includeTurns": False})
    thread = state.get("thread", {})
    save("AUTHOR_READONLY_STATUS.json", {
        "at": now(), **{key: thread.get(key) for key in ("id", "status", "cwd")},
        "includeTurns": False, "resume_requested": False,
    })
    print(json.dumps({"old_goal_status": goal.get("status"),
                      "author_thread_id": author["thread_id"],
                      "author_status": thread.get("status"), "model_calls": 0}))
except Exception as exc:
    save("READONLY_FAILURE.json", {"at": now(), "error": str(exc),
                                 "model_calls": 0, "no_automatic_retry": True})
    raise
finally:
    p.stdin.close()
    try:
        p.wait(timeout=20)
        save("PROCESS_EXIT.json", {"at": now(), "pid": p.pid, "exit_code": p.returncode})
    except subprocess.TimeoutExpired:
        save("PROCESS_REMAINS.json", {"at": now(), "pid": p.pid,
                                    "creation_time_100ns": process_time(p.pid),
                                    "status": "UNKNOWN", "model_calls": 0})
