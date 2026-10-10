"""Read-only same-Goal recheck after complete immutable remote publication readback.

Reuses the existing finite app-server client's initialize and Goal RPCs only.
No Goal set, thread resume/start, model request, configuration edit or process kill.
The original failed driver and every receipt are left unchanged.
"""
from pathlib import Path
from datetime import datetime, timezone
import json, os, queue, subprocess, threading, time

B = Path(__file__).resolve().parents[1]
G = Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation')
N = '01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
O = '01a080e3-282a-72b1-9b37-66bc1ef76205'
C = B / 'runtime/start_goal_read_001'
now = lambda: datetime.now(timezone.utc).isoformat()
completed = json.loads((Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_132/CB_COMPACT_FEASIBILITY_01')/'runtime/app_native_execution_001/MATH_COMPLETED_READBACK.json').read_bytes())
assert completed['thread']['id'] == N
assert completed['latestTurn']['id'] == '01a11bc0-0df8-7743-8bbd-7644648ac953'
assert completed['latestTurn']['status'] == 'completed' and completed['latestTurn'].get('error') is None
assert not C.exists(), 'Existing closure must be read, never duplicated.'
pub = json.loads((Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_132/CB_COMPACT_FEASIBILITY_01')/'runtime/publication/REMOTE_READBACK.json').read_bytes())
assert pub['remote_all_archive_files_byte_equal'] is True
C.mkdir()

def save(name, value):
    f = C/name
    assert not f.exists(), str(f)
    f.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')

cmd = [r'C:\Program Files\nodejs\node.exe',
       r'C:\Users\dell\AppData\Roaming\npm\node_modules\@openai\codex\bin\codex.js',
       'app-server', '--stdio', '-c', 'model="gpt-6-astra"', '-c', 'model_reasoning_effort="ultra"']
p = subprocess.Popen(cmd, cwd=G, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                     stderr=subprocess.PIPE, text=True, encoding='utf-8',
                     env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
q = queue.Queue()
def read_stdout():
    for line in p.stdout:
        q.put(line)
    q.put(None)
def drain_stderr():
    for _ in p.stderr:
        pass  # Never export account/configuration or private client diagnostics.
threading.Thread(target=read_stdout, daemon=True).start()
threading.Thread(target=drain_stderr, daemon=True).start()
seq = 0
def send(obj):
    p.stdin.write(json.dumps(obj, ensure_ascii=False)+'\n')
    p.stdin.flush()
def rpc(method, params):
    global seq
    assert method in {'initialize','thread/read','thread/goal/get'}
    if method != 'initialize':
        assert params['threadId'] in {N,O}
    if method == 'thread/goal/set':
        assert params == {'threadId':N,'status':'paused'}
    seq += 1
    req = {'id':seq,'method':method,'params':params}
    save(f'REQUEST_{seq:03}.json', req)
    send(req)
    end = time.monotonic()+60
    while time.monotonic() < end:
        try:
            line = q.get(timeout=.3)
        except queue.Empty:
            continue
        if line is None:
            raise RuntimeError('Supported finite client ended before RPC return')
        v = json.loads(line)
        if v.get('id') != seq:
            continue  # No private item/notification stream is persisted.
        if 'error' in v:
            save(f'RESPONSE_{seq:03}.json', v)
            raise RuntimeError('Supported Goal RPC rejected; not retried')
        r = v['result']
        if method == 'thread/read':
            r = {'thread':{k:r['thread'].get(k) for k in ('id','cwd','status')},'private_items_omitted':True}
        save(f'RESPONSE_{seq:03}.json', {'id':seq,'result':r})
        return r

try:
    save('STARTING.json', {'at':now(),'native_client_pid':p.pid,
        'actual_entry':'existing supported finite app-server Goal-only client',
        'mathematical_turns_started':0,'model_test_requests':0,'new_Goals':0,
        'shared_service_changes':0,'permission_overrides':0,'backend':'UNKNOWN'})
    rpc('initialize', {'clientInfo':{'name':'cb_degree2_last_trial01_start_goal_read','version':'1.0'},'capabilities':{'experimentalApi':True}})
    send({'method':'initialized','params':{}})
    old = rpc('thread/goal/get', {'threadId':O})
    before = rpc('thread/goal/get', {'threadId':N})
    expected = (B/'CURRENT_GOAL_OBJECTIVE.md').read_text(encoding='utf-8').strip()
    assert old['goal']['status'] == 'paused'
    assert before['goal']['objective'] == expected and before['goal']['createdAt'] == 1790920402
    rpc('thread/read', {'threadId':N,'includeTurns':False})
    # Read-only post-publication observation: no Goal set operation.
    after = rpc('thread/goal/get', {'threadId':N})
    old_after = rpc('thread/goal/get', {'threadId':O})
    assert after['goal']['status'] == 'paused' and after['goal']['objective'] == expected
    assert after['goal']['createdAt'] == before['goal']['createdAt']
    assert old_after == old, 'Old Goal changed while observing closure'
    save('START_GOAL_READBACK.json', {'at':now(),'same_goal_native':N,'Goal_status':'paused',
        'objective_and_createdAt_preserved':True,'old_Goal_unchanged_paused':True,
        'mathematical_turn_readback':completed['latestTurn'],
        'Goal_resume_performed':False,'automatic_next_batch':False,
        'historical_counters_reset':False,'global_queues':'UNKNOWN_UNTOUCHED',
        'Goal_writes':0,'private_archive_head':pub['head']})
    print(json.dumps({'status':'SUPPORTED_SAME_GOAL_START_READBACK','at':now(),'native_uuid':N}), flush=True)
except Exception as e:
    save('ACTUAL_INTERFACE_ERROR.json', {'at':now(),'error':str(e),'not_retried':True,'no_old_Goal_write':True})
    raise
finally:
    p.stdin.close()
    try:
        p.wait(timeout=20)
    except subprocess.TimeoutExpired:
        save('PROCESS_REMAINS.json', {'pid':p.pid,'not_killed':True})
    else:
        save('PROCESS_EXIT.json', {'at':now(),'pid':p.pid,'exit_code':p.returncode})
