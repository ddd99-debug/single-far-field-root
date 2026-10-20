"""Control-only archive after the independent close path; never resumes research."""
from pathlib import Path
import datetime
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[3]
R = ROOT / "runtime"
TAG = "CONTROL_FINAL_004"
GOAL = "01a142a2-c65a-7932-8fcb-cc05c5f7674b"

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def put(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write("\n")

def observe(pid):
    code = (
        "$p=Get-CimInstance Win32_Process -Filter 'ProcessId = "
        + str(pid)
        + "'; if($p){[pscustomobject]@{pid=$p.ProcessId;created="
          "$p.CreationDate.ToUniversalTime().ToString('o');command=$p.CommandLine} "
          "| ConvertTo-Json -Compress}"
    )
    raw = subprocess.check_output(["powershell", "-NoProfile", "-Command", code])
    return json.loads(raw.decode("utf-8-sig")) if raw.strip() else None

assert not (R / (TAG + "_SELECTION.json")).exists()
gate = json.loads((R / "DEADLINE_GATE_READBACK.json").read_text())
pause = json.loads((R / "DEADLINE_GOAL_PAUSE_READBACK.json").read_text())
finished = json.loads((R / "WATCHDOG_FINISHED.json").read_text())
tool_readback = json.loads((R / "GOAL_TOOL_PAUSED_READBACK.json").read_text())
actual_tool_goal = tool_readback["goal"]
clock = json.loads((R / "RUN_CLOCK.json").read_text())
assert gate["status"] == "CLOSED"
assert pause["identity_preserved"]
assert pause["readback"]["goal"]["threadId"] == GOAL
assert pause["readback"]["goal"]["status"] == "paused"
assert actual_tool_goal["threadId"] == GOAL and actual_tool_goal["status"] == "paused"
assert actual_tool_goal["createdAt"] == pause["readback"]["goal"]["createdAt"]
assert finished["goal_status"] == "paused"
assert (R / "production_goal_rpc/STOP.json").is_file()

owned = []
for path in sorted((R / "owned").glob("*.json")):
    entry = json.loads(path.read_text())
    current = observe(entry["pid"])
    same = bool(current and current["created"] == entry["created"])
    owned.append({
        "entry": entry, "observed_at_utc": now(), "current_process": current,
        "same_owned_process_alive": same,
        "interpretation": "ABSENT" if not current else
                          ("OWNED_STILL_ALIVE" if same else "PID_REUSED_NOT_OWNED"),
    })
assert not any(item["same_owned_process_alive"] for item in owned)
armed = json.loads((R / "WATCHDOG_ARMED.json").read_text())
watchdog_current = observe(armed["pid"])
assert not (watchdog_current and
            "production_watchdog.py" in watchdog_current.get("command", "") and
            str(ROOT).lower() in watchdog_current.get("command", "").lower())
native_prefix = str(ROOT / "native").replace("'", "''")
native_query = (
    "$r013NativePrefix='" + native_prefix + "';"
    "$rows=@(Get-CimInstance Win32_Process | Where-Object { "
    "$_.ProcessId -ne $PID -and $_.CommandLine -and "
    "($_.CommandLine.Replace('/','\\').Contains($r013NativePrefix)) } | "
    "Select-Object ProcessId,ParentProcessId,Name,"
    "@{n='CreatedUtc';e={$_.CreationDate.ToUniversalTime().ToString('o')}},CommandLine);"
    "ConvertTo-Json -InputObject $rows -Depth 4 -Compress"
)
native_raw = subprocess.check_output(
    ["powershell", "-NoProfile", "-Command", native_query]
)
native_remaining = json.loads(native_raw.decode("utf-8-sig"))
assert native_remaining == [], (
    "A process with the exact R013 native workspace remains; do not claim stop.",
    native_remaining,
)
completed = []
for path in sorted((R / "dispatches").glob("*/DISPATCH.json")):
    completion = json.loads((path.parent / "COMPLETION.json").read_text())
    assert completion["exit_code"] == 0 and completion["final_exists"]
    completed.append({"stage": path.parent.name, "completion": completion})
put(R / "FINAL_OWNED_PROCESS_READBACK.json", {
    "at_utc": now(), "owned": owned, "all_owned_model_runners_absent": True,
    "watchdog_current": watchdog_current,
    "watchdog_own_process_finished": True,
    "exact_R013_native_workspace_process_scan": native_remaining,
    "orphan_native_or_mcp_processes_observed": False,
    "all_model_stages_completed_naturally": completed,
    "provider_cancellation": "UNKNOWN; no cancellation was needed or claimed "
                             "for the naturally completed stages.",
    "other_project_targets": [],
})
math_pub = json.loads((ROOT / "delivery/MATH_FINAL_003_PUBLICATION.json").read_text())
math_readback = json.loads((ROOT / "delivery/MATH_FINAL_003_REMOTE_READBACK.json").read_text())
assert math_readback["all_equal"] and math_readback["commit"] == math_pub["commit"]
changed = subprocess.check_output([
    "git", "diff", "--name-only", "6712d3bcddee230a72b7e1b225fa08d716cb8745", "HEAD"
], cwd=REPO).decode().splitlines()
prefix = ROOT.relative_to(REPO).as_posix() + "/"
assert changed and all(path.startswith(prefix) for path in changed)
put(R / "BASELINE_TO_DELIVERY_PATH_AUDIT.json", {
    "at_utc": now(),
    "math_baseline": "6712d3bcddee230a72b7e1b225fa08d716cb8745",
    "head_before_control_archive": subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=REPO
    ).decode().strip(),
    "changed_paths": changed,
    "all_within_R013": True,
    "preexisting_uncommitted_old_changes_not_adopted": True,
})
control_text = f"""# R013 最终控制回读

记录时间：{now()}。本文件仅归档已发生的停止与回读，不继续数学或派发模型。

同一原 Goal `{GOAL}` 已通过本轮独立收尾路径真实暂停；原 createdAt、
objective 与二维绑定保持。随后 `functions.get_goal` 也读回 `paused`。
本轮为有限事后裁决后的 **BOUNDED_CHECKPOINT**，不是原题完成。

| 事项 | 实际回执 |
|---|---|
| 原 activation | `{clock['activation_id']}` |
| 原 T0 | `{clock['T0_utc'] if 'T0_utc' in clock else clock.get('t0_utc', 'see runtime/RUN_CLOCK.json')}` |
| 未改变的最大截止 | `{clock['hard_end_utc']}` |
| 关闭派发 | `{gate['at_utc']}`；`{gate['reason']}`；门为 CLOSED |
| 同一 Goal 暂停并原生回读 | `{pause['at_utc']}`；identity_preserved=true |
| 独立控制器完成 | `{finished['at_utc']}`；自有 stdio 客户端已退出 |
| 自有数学阶段 | {len(completed)} 个阶段均有 exit_code=0 和真实完成记录 |
| 自有模型包装进程 | 按 PID 与创建时间读回均不存在；未误停复用 PID 或他项 |

原 main 的最终数学裁决和两份新非作者审查见 REPORT.md、REVIEW_SCOPE.md。
有限原同远场纤维是限定成果；M、X0、一般 N2、一般 X2、原 CB2D 未证。
固定数学提交 `{math_pub['commit']}` 的 {math_readback['file_count']} 个提交文件已逐文件远端
原字节回读一致。控制记录随后单独提交并回读，不将数学状态倒写成整题成功。

关键凭据：

- `runtime/EARLY_CLOSE_REQUEST.json`：实际数学条件、固定交付和所有模型自然完成后才请求提前收尾。
- `runtime/DEADLINE_GATE_READBACK.json`：关闭派发有独立凭据。
- `runtime/DEADLINE_OWNED_STOP.json`：仅本次自有登记任务的停止／已不存在记录。
- `runtime/DEADLINE_GOAL_PAUSE_READBACK.json`：原生接口请求、返回与同身份暂停读回。
- `runtime/GOAL_TOOL_PAUSED_READBACK.json`：外层 Goal 工具的实际暂停状态。
- `runtime/FINAL_OWNED_PROCESS_READBACK.json`：最终自有在途核对。
- `runtime/production_goal_rpc/RPC.jsonl`、`STOP.json`：真实接口链与自有控制客户端退出。
- `runtime/BASELINE_TO_DELIVERY_PATH_AUDIT.json`：固定基线后的提交路径仅在 R013。

供应商取消未取得回执，状态保留 UNKNOWN；本次所有模型阶段已经自然结束，
没有把“停止本机包装”写成“供应商已取消”。没有改旧轮、recovery 或其他项目，
没有开启新 Goal、替代 main、共享服务或自动化，不自动 R014。
旧 memory/search 拒绝和缺项继续保留。下一研究动作需新用户授权。
"""
with (ROOT / "CONTROL_STOP.md").open("x", encoding="utf-8") as stream:
    stream.write(control_text)

selected = [
    ROOT / "CONTROL_STOP.md",
    ROOT / "delivery/MATH_FINAL_003_PUBLICATION.json",
    ROOT / "delivery/MATH_FINAL_003_REMOTE_READBACK.json",
    ROOT / "delivery/MATH_FINAL_003_ISOLATION.json",
]
for name in [
    "EARLY_CLOSE_REQUEST.json", "DEADLINE_GATE_READBACK.json",
    "DEADLINE_OWNED_STOP.json", "DEADLINE_GOAL_PAUSE_READBACK.json",
    "GOAL_TOOL_PAUSED_READBACK.json", "WATCHDOG_FINISHED.json",
    "DISPATCH_GATE.json", "FINAL_OWNED_PROCESS_READBACK.json",
    "BASELINE_TO_DELIVERY_PATH_AUDIT.json",
    "request_final_close.py", "prepare_control_archive.py",
    "MATH_FINAL_003_REQUEST.json", "MATH_FINAL_003_ADD_RETURN.json",
    "MATH_FINAL_003_INDEX_BYTE_AUDIT.json", "MATH_FINAL_003_COMMIT_RETURN.json",
    "MATH_FINAL_003_PUSH_REQUEST.json", "MATH_FINAL_003_PUSH_RETURN.json",
]:
    selected.append(R / name)
for path in (R / "production_goal_rpc").iterdir():
    if path.is_file():
        selected.append(path)
for name in ["PAUSE_PENDING.json", "PAUSE_PENDING_RESOLVED.json"]:
    if (R / name).is_file():
        selected.append(R / name)
selected.extend((R).glob("PAUSE_FAILED_*.json"))
for path in selected:
    assert path.is_file(), path
put(R / (TAG + "_SELECTION.json"), {
    "at_utc": now(),
    "paths": sorted(set(path.relative_to(REPO).as_posix() for path in selected)),
    "scope": "Control-only incremental archive after actual stop and pause/readback; "
             "no mathematical continuation or model work.",
})
print(json.dumps({
    "tag": TAG, "selected": len(set(selected)), "same_goal": GOAL,
    "goal_status": actual_tool_goal["status"], "models_completed": len(completed),
}))
