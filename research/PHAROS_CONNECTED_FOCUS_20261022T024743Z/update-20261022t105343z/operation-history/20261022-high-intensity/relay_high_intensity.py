from pathlib import Path
import datetime
import hashlib
import json
import subprocess

root = Path('/home/ddd/src/Pharos')
name = 'cb-uniqueness-20261010t153933z'
project = root / 'runtime/projects' / name
ops = Path('/mnt/g/AI4Math/Pharos-local/research-steering/20261022-high-intensity')
packet = project / 'materials/high-intensity-20261022'
user = '我建议现在进入高强度攻坚。'

panes = subprocess.check_output(['tmux', 'list-panes', '-t', '=pharos-v3-cb1010', '-F', '#{pane_id}\t#{pane_current_path}'], text=True).strip().splitlines()
assert len(panes) == 1, panes
pane, cwd = panes[0].split('\t', 1)
assert Path(cwd).resolve() == project.resolve(), cwd
assert not (ops / 'DELIVERY.json').exists(), 'Already delivered; inspect rather than repeat.'
assert not packet.exists(), 'Packet exists; inspect before retry.'

policy = {
    'id': 'HIGH_INTENSITY_ORIGINAL_3D_20261022',
    'recorded_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'user_request_verbatim': user,
    'scope_interpretation': 'Intensify the already authorized original 3D counterexample campaign now; native main owns exact routes and assignments.',
    'capacity': 'Keep the current suggestion of about six actually running combined workers/helpers, dynamic under main judgment; promptly consume returns and replenish useful distinct work.',
    'priorities_in_existing_context': [
        'Original-target endpoint: two distinct fully legal connected 3D obstacles with exact same original-plane complete complex far field.',
        'Attack the missing connections between an actual same-body small-residual seed, real physical response, affordable same-design control and exact nonlinear closure.',
        'Parallel technical proof work, source-grounded novel mechanisms and independent counterpressure chosen by main.',
        'Use Rethlas reviewed positives and precise failure/read ledgers to avoid duplicate work.'
    ],
    'progress_standard': 'New usable mathematical inputs or a concrete endpoint gap reduced; actual launches and candidate volume alone are not mathematical progress.',
    'preserve': ['useful in-flight work and frozen submissions', 'fixed original problem', 'models and current account', 'one native gate at a time', 'existing review anchors and route stop-loss', 'all accepted and unverified history at its exact status'],
    'two_dimensional_project': 'Paused/stopped; no resume authorized.',
    'deadline_budget': 'No new fixed time/token budget or automatic extension of failed designs.',
    'publication': 'No new upload or external message requested.'
}

start = '''# Latest human instruction: enter high-intensity research now

Exact human words are in USER_REQUEST.txt. Read this packet fully and append the
verbatim request to your own expert_guidance/INSTRUCTIONS.md. Ops interprets the
request in the already authorized scope: intensify the existing 3D original-target
counterexample campaign, using the dynamic suggestion of approximately SIX
actually running research workers/helpers. Main keeps mathematical authority.

You already had six actual roles at the ops readback. Preserve useful in-flight
research and the frozen current gate; strengthen prompt synthesis and useful
successor dispatch as roles return. A role is counted only while actually live.
Choose the useful worker/helper mix dynamically. No ceremonial new actors,
repeated source surveys or duplicate proof tasks are needed for this instruction.

The expert's intended outcome remains the original complete proof or strict
counterexample; the current campaign focuses the latter. Prioritize new inputs
that connect actual same-body seed, physical response, same-design costs and
complete real zero-wall closure. Existing accepted A36 and the now-repaired N37
can be used at their exact verified scopes once you confirm their native facts;
no automatic endpoint inference follows. Reuse Rethlas positives and failure
records precisely. Main may choose autonomous genuinely new mechanisms and
independent counterpressure when they address a load-bearing endpoint gap.

Keep the fixed mathematical problem, models/current desktop account, one in-flight
native gate, existing wall-clock controls/macro reviews and route stop-loss.
High intensity creates no new time/token budget or permission to prolong a
failed design without a new input. 2D remains explicitly paused and stopped.
No new upload or external messaging is requested.

Update your own standing guidance and allocation/checkpoint records. Write a
brief human_report/HIGH_INTENSITY_ACK_20261022.md with how you are implementing
this instruction, actual live roles/tasks, the original endpoint gaps addressed,
and the next existing review/stop-loss criteria. Existing six-role state may be
reused; no model actor or native gate is needed just to acknowledge the message.
Ops will independently verify liveness and report concrete execution to the user.
'''

ops.mkdir(parents=True, exist_ok=True)
packet.mkdir(parents=True)
for dest in (ops, packet):
    (dest / 'USER_REQUEST.txt').write_text(user + '\n', encoding='utf-8')
    (dest / 'POLICY.json').write_text(json.dumps(policy, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    (dest / 'START_HERE.md').write_text(start, encoding='utf-8')

operator = root / 'OPERATOR.md'
before = operator.read_bytes()
(ops / 'OPERATOR.before.md').write_bytes(before)
header = '''# Current human instruction — HIGH_INTENSITY_ORIGINAL_3D_20261022

用户原文：''' + user + '''

Interpret within the current authorized 3D original-counterexample campaign:
intensify endpoint-focused research now, aim to keep about SIX actually running
combined workers/helpers dynamically, consume returns promptly and replenish
useful distinct tasks. Main owns mathematical choices, task mix and novel
mechanisms. Focus the missing same-design connections among actual small-residual
seed, physical response, affordable control and complete real zero-wall closure;
reuse reviewed Rethlas mechanisms and exact failure records without duplication.

Preserve useful in-flight work, frozen gates, original problem, current models
and account, one native gate, existing review anchors and route stop-loss.
No new fixed deadline/budget or upload. 2D remains explicitly PAUSED/STOPPED.
Packet: materials/high-intensity-20261022/START_HERE.md.

---

'''
operator.write_bytes(header.encode('utf-8') + before)

message = '''[Latest explicit human instruction relayed by ops; 3D only]
用户原文：''' + user + '''
Read materials/high-intensity-20261022/START_HERE.md and POLICY.json completely.
Within the already authorized campaign, enter intensive endpoint-focused work
now: keep about six genuinely live workers/helpers dynamically, promptly consume
returns and start useful successors. Main owns exact assignments/new mechanisms.
Preserve current valuable in-flight tasks and the single frozen gate. Prioritize
the missing same-design connections among actual seed, physical response, costs
and full real-wall closure, with exact Rethlas reuse and no duplicate research.
Keep model/account, original target, review anchors and stop-loss; 2D paused.
Please record the exact human instruction and write HIGH_INTENSITY_ACK_20261022.md
with the actual execution and next existing review. No extra gate/upload/actor is
needed merely for this operational acknowledgment. Ops has observed six live
research roles and the repaired N37 native correct/0/0; confirm/use exact scopes.
'''
(ops / 'MAIN_MESSAGE.txt').write_text(message, encoding='utf-8')
buffer = 'ops-high-intensity-20261022'
subprocess.run(['tmux', 'load-buffer', '-b', buffer, '-'], input=message.encode(), check=True)
subprocess.run(['tmux', 'paste-buffer', '-p', '-d', '-b', buffer, '-t', pane], check=True)
subprocess.run(['tmux', 'send-keys', '-t', pane, 'Enter'], check=True)
receipt = {
    'sent_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'project': name, 'pane': pane, 'verified_current_path': cwd,
    'message_sha256': hashlib.sha256(message.encode()).hexdigest(),
    'operator_before_sha256': hashlib.sha256(before).hexdigest(),
    'operator_after_sha256': hashlib.sha256(operator.read_bytes()).hexdigest(),
    'delivery': 'native main tmux bracketed paste plus Enter, no interruption',
    'two_dimensional_project_touched': False
}
(ops / 'DELIVERY.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(receipt, ensure_ascii=False, indent=2))
