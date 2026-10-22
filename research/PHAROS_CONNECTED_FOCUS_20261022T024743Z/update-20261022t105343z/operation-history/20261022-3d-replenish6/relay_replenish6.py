from pathlib import Path
import datetime
import hashlib
import json
import subprocess

root = Path('/home/ddd/src/Pharos')
name = 'cb-uniqueness-20261010t153933z'
project = root / 'runtime/projects' / name
ops = Path('/mnt/g/AI4Math/Pharos-local/research-steering/20261022-3d-replenish6')
packet = project / 'materials/replenish6-closure-mechanisms-20261022'
user = '让三维 main 尽快安排后继任务，尽量维持约6个实际运行的研究角色，允许动态调整；重点探索能突破整张零边界闭合缺口的新机制，充分利用 Rethlas 历史，避免重复研究。'

panes = subprocess.check_output(['tmux', 'list-panes', '-t', '=pharos-v3-cb1010', '-F', '#{pane_id}\t#{pane_current_path}'], text=True).strip().splitlines()
assert len(panes) == 1, panes
pane, cwd = panes[0].split('\t', 1)
assert Path(cwd).resolve() == project.resolve(), cwd
assert not (ops / 'DELIVERY.json').exists(), 'Already delivered; do not resend.'
assert not packet.exists(), 'Existing packet; inspect before retry.'

policy = {
    'id': 'REPLENISH_SIX_CLOSURE_MECHANISMS_20261022',
    'recorded_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'user_request_verbatim': user,
    'project': name,
    'suggested_running_research_count': 6,
    'counting': 'Actually live native workers + native pharos sub helpers; main and verifier excluded.',
    'six_is_advisory_and_dynamic': True,
    'prompt_replenishment': 'Arrange and launch useful distinct successor tasks promptly after returns; do not wait for the next timed beat just to refill useful capacity.',
    'mathematical_focus': 'New mechanisms that can overcome the complete real zero-wall closure gap for the original connected 3D counterexample.',
    'history': 'Reuse Rethlas reviewed positive mechanisms at their exact scope, consult existing public failure and coverage records, avoid duplicate research.',
    'native_main_owns': ['mathematical routes', 'worker/helper mix', 'exact assignments', 'dynamic variations', 'correctness gates'],
    'unchanged': ['fixed original problem', '3D original-counterexample focus', 'models and current account', 'single in-flight native verification', 'existing control/macro review anchors', 'route stop-loss and preservation of useful in-flight work'],
    'two_dimensional_project': 'Explicitly paused/stopped; no restart authorized.',
    'publication': 'No additional archive/upload requested.'
}

instructions = '''# Human instruction: promptly replenish useful research toward six

Read USER_REQUEST.txt and POLICY.json completely. This is the latest explicit
human instruction for this 3D project. The six-role suggestion remains dynamic,
but the human now explicitly asks for prompt successor assignments and for
approximately six research roles to remain ACTUALLY RUNNING as work returns.
The previous six launches do not satisfy the present replenishment request.

Arrange and start useful differentiated successors now at the next safe action;
do not merely save an allocation plan or wait for the next scheduled control beat
to use available capacity. Count workers and native pharos sub helpers together;
main and verifier are separate. Main chooses the mix, exact questions, routes and
dynamic variations. Temporary count changes are allowed and should be explained;
do not create ceremonial/duplicated tasks or inflate liveness with ended actors.

The mathematical priority is the ORIGINAL 3D connected-obstacle counterexample:
explore new mechanisms capable of crossing the complete real zero-wall closure
gap identified in the 12:00 review. Preserve useful a35 work through its natural
return. Use the current key-failures synthesis and the actual Rethlas sources to
avoid repeating the parked approximation-plus-unspecified-inverse inference or
the failed curvature-range probe without an independent new input. Historical
reviewed mechanisms retain their credit at their exact scope. New assignments
should identify the genuinely new load-bearing arrow and their relation to the
original complete-wall endpoint, along with the relevant already-read history.
Main owns mathematical judgment; this packet does not prescribe specific routes.

Keep the fixed PROBLEM, original plane/load/full complex far-field conditions,
models/current account, native correctness rules and single verification gate.
Existing review anchors and route stop-loss remain; no new research deadline,
unnecessary re-audit of history or publication is requested. 2D stays explicitly
PAUSED and STOPPED; do not resume it.

Append the exact user instruction to expert_guidance/INSTRUCTIONS.md and update
your own GUIDANCE/allocation records. After actual dispatch, record a concise
acknowledgment in human_report/REPLENISH_SIX_ACK_20261022.md and the actual live
role/task table in control/replenish6-20261022/STATE.json. State what is already
running, not merely planned, and reasons for any temporary variation. The ops
helper will verify actual liveness independently. No proof or verification call
is needed just to acknowledge this instruction.
'''

ops.mkdir(parents=True, exist_ok=True)
packet.mkdir(parents=True)
for destination in (ops, packet):
    (destination / 'USER_REQUEST.txt').write_text(user + '\n', encoding='utf-8')
    (destination / 'POLICY.json').write_text(json.dumps(policy, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    (destination / 'START_HERE.md').write_text(instructions, encoding='utf-8')

operator = root / 'OPERATOR.md'
before = operator.read_bytes()
(ops / 'OPERATOR.before.md').write_bytes(before)
header = '''# Current human instruction — REPLENISH_SIX_CLOSURE_MECHANISMS_20261022

用户原文：''' + user + '''

3D cb-uniqueness-20261010t153933z: promptly arrange and START useful successor
tasks; aim to maintain approximately SIX ACTUALLY RUNNING combined workers and
native pharos sub helpers, beyond main. Six remains a dynamic suggestion, not a
rigid count/cap. Main owns exact mathematical routes and assignments. Prior
six launches do not replace replenishment after completed returns.

Focus new mechanisms on the complete real zero-wall closure gap for the original
connected 3D counterexample. Reuse reviewed Rethlas positives at exact scope and
existing failure/read records to avoid repeated research. Preserve useful
in-flight work, existing model/account, one verification gate, reviews and
route stop-loss. No new upload or fixed deadline. 2D remains PAUSED/STOPPED.
Packet: materials/replenish6-closure-mechanisms-20261022/START_HERE.md.

---

'''
operator.write_bytes(header.encode('utf-8') + before)

message = '''[Explicit human instruction relayed by deployment ops; 3D only]
用户原文：''' + user + '''
Read materials/replenish6-closure-mechanisms-20261022/START_HERE.md and POLICY.json
completely. This strengthens prompt replenishment under the existing dynamic
six-role suggestion. Please actually launch useful distinct successor tasks now
at the next safe action, rather than only recording a plan; main owns the exact
new mechanisms and worker/helper mix. Use the 12:00 failure synthesis and exact
Rethlas history; preserve useful a35 work, stop-loss/review anchors, model/account
and the original target. 2D stays paused. Append the exact instruction to your
guidance and write REPLENISH_SIX_ACK_20261022.md plus
control/replenish6-20261022/STATE.json after dispatch with actual live tasks/count.
No new gate or upload is needed for this operational acknowledgment.
'''
(ops / 'MAIN_MESSAGE.txt').write_text(message, encoding='utf-8')
buffer = 'ops-replenish6-20261022'
subprocess.run(['tmux', 'load-buffer', '-b', buffer, '-'], input=message.encode('utf-8'), check=True)
subprocess.run(['tmux', 'paste-buffer', '-p', '-d', '-b', buffer, '-t', pane], check=True)
subprocess.run(['tmux', 'send-keys', '-t', pane, 'Enter'], check=True)
receipt = {
    'sent_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'project': name, 'pane': pane, 'verified_current_path': cwd,
    'packet': str(packet), 'message_sha256': hashlib.sha256(message.encode()).hexdigest(),
    'operator_before_sha256': hashlib.sha256(before).hexdigest(),
    'operator_after_sha256': hashlib.sha256(operator.read_bytes()).hexdigest(),
    'delivery_means': 'native main tmux bracketed paste plus Enter; no interruption',
    'two_dimensional_project_touched': False
}
(ops / 'DELIVERY.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(receipt, ensure_ascii=False, indent=2))
