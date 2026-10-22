from pathlib import Path
import datetime
import hashlib
import json
import subprocess

ROOT = Path('/home/ddd/src/Pharos')
PROJECT_NAME = 'cb-uniqueness-20261010t153933z'
PROJECT = ROOT / 'runtime/projects' / PROJECT_NAME
OPS = Path('/mnt/g/AI4Math/Pharos-local/research-steering/20261022-3d-advisory6')
PACKET = PROJECT / 'materials/parallel6-advisory-20261022'
USER = '加大马力，三维实际运行的研究角色提升到6个（仅建议），允许助手，允许动态变化；把我的watch命令行告诉我'
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()

# Validate the live native recipient before changing or sending anything.
panes = subprocess.check_output([
    'tmux', 'list-panes', '-t', '=pharos-v3-cb1010',
    '-F', '#{pane_id}\t#{pane_current_path}'
], text=True).strip().splitlines()
assert len(panes) == 1, panes
pane, cwd = panes[0].split('\t', 1)
assert Path(cwd).resolve() == PROJECT.resolve(), cwd
assert not (OPS / 'DELIVERY.json').exists(), 'Already delivered; inspect receipt instead of repeating.'
assert not PACKET.exists(), 'Packet already exists; inspect before retrying.'

policy = {
    'id': 'THREE_DIMENSIONAL_ADVISORY_SIX_20261022',
    'authorized_at_utc': NOW,
    'project': PROJECT_NAME,
    'user_request_verbatim': USER,
    'supersedes': 'Only the 3D main+two combined research-share ceiling in RESOURCE_FOCUS_20261022.',
    'suggested_active_research_roles': 6,
    'role_counting': ['Pharos workers', 'native pharos sub helpers'],
    'main_counted_in_six': False,
    'verifier_counted_in_six': False,
    'six_is_advisory_not_a_rigid_cap_or_exact_requirement': True,
    'dynamic_mix_and_concurrency_owned_by_main': True,
    'counterexample_focus': 'Preserve current original-target 3D counterexample campaign and autonomous route choice.',
    'history_reuse': 'Use Rethlas mechanisms at their exact established scope, check existing reports/tasks and coverage before duplicating work; preserve unknown coverage honestly.',
    'unchanged': ['original mathematical target', 'current models and desktop account', 'single native verification gate', 'existing control/macro reviews and route stop-loss triggers'],
    'two_dimensional_project': 'sff2d-connected remains explicitly paused and stopped; no resume is authorized.',
    'publication': 'No new archive/upload requested by this concurrency change.'
}

start_here = '''# Human instruction: 3D advisory concurrency of six

Read this packet fully and execute the new human instruction. Exact Chinese request
is in USER_REQUEST.txt; POLICY.json records its operational interpretation.

The old main+2 ceiling for THIS 3D project is superseded. Aim now for approximately
SIX actually running research roles in addition to main, counting workers AND
native pharos sub helpers together. Six is explicitly a SUGGESTION: main owns the
useful mix and may vary the count dynamically. There is no fixed worker/helper
ratio, no compulsory six-slot ceremony and no reinstated 3C3U or 50/50 allocation.
Preserve useful in-flight work and start differentiated useful work toward the
new suggested concurrency now; a saved plan alone is not execution. Main alone
chooses mathematical tasks and routes. Use native pharos sub for helpers so the
watcher can see them. Avoid duplicate tasks or hidden/untracked actors.

Continue the current original-target 3D counterexample focus, with autonomous
exploration and proper reuse of Rethlas history. Check existing reports and exact
historical scope before repeating work; unregistered history is not automatically
false, and unknown coverage must not be called fully read. Do not relabel weaker
geometries, auxiliary models or numerical candidates as an original counterexample.
No change to PROBLEM.md, models, account, verifier gate, mathematical fact status
or publication is requested. Keep existing stop-loss and control/macro reviews,
including the recorded 2026-10-22 12:00 Asia/Hong_Kong review if it is still pending;
this expansion does not reset or postpone them. Six is a resource suggestion,
not a new mathematical deadline and not an instruction to pause an unsolved Goal.

2D sff2d-connected remains explicitly PAUSED and STOPPED. Do not restart it.

Please append the exact human request to your expert_guidance/INSTRUCTIONS.md and
update your own GUIDANCE.md / allocation records to supersede the old two-share
ceiling. When allocation has actually started, write
human_report/PARALLEL_SUGGESTION_6_ACK_20261022.md and
control/parallel-suggestion-6-20261022/STATE.json with: acknowledged policy,
currently running workers/helpers and their distinct current questions, actual
count, rationale for any temporary variation, and next review / stop-loss state.
Use existing stores and normal correctness rules; no fact submission or extra
verification is needed just to acknowledge this operational change.
'''

OPS.mkdir(parents=True, exist_ok=True)
PACKET.mkdir(parents=True)
for destination in (OPS, PACKET):
    (destination / 'USER_REQUEST.txt').write_text(USER + '\n', encoding='utf-8')
    (destination / 'POLICY.json').write_text(json.dumps(policy, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    (destination / 'START_HERE.md').write_text(start_here, encoding='utf-8')

operator = ROOT / 'OPERATOR.md'
before = operator.read_bytes()
(OPS / 'OPERATOR.before.md').write_bytes(before)
header = '''# Current human instruction — THREE_DIMENSIONAL_ADVISORY_SIX_20261022

用户原文：''' + USER + '''

3D cb-uniqueness-20261010t153933z: replace the former main+2 research-share
ceiling with a SUGGESTED target of about SIX actually running research roles,
workers AND native helpers counted together, in addition to main. Main owns the
dynamic mix, useful task choice and variations in concurrency; six is neither a
hard cap nor an exact-count mandate. Preserve current original-counterexample
focus, Rethlas reuse without duplicate research, models/current account, one
verification gate, and existing reviews / route stop-loss. No fixed 3C3U split.

2D sff2d-connected remains explicitly PAUSED and STOPPED. No resume authorized.
Prior verified archive remains intact; this instruction does not request another
upload. All older main+2 wording below is historical for 3D after this instruction.
Native main material: materials/parallel6-advisory-20261022/START_HERE.md.

---

'''
operator.write_bytes(header.encode('utf-8') + before)

message = '''[Human instruction relayed by deployment ops; 3D only]
用户原文：''' + USER + '''
Read materials/parallel6-advisory-20261022/START_HERE.md and POLICY.json completely.
The old main+2 ceiling is superseded: target approximately SIX actually running
research roles (workers + native pharos sub helpers), advisory and dynamic under
your judgment. Keep current original-counterexample focus, Rethlas reuse and
existing review/stop-loss anchors; 2D remains paused. Record the exact instruction
in your guidance and start useful distinct work toward the suggested concurrency.
Please write the requested PARALLEL_SUGGESTION_6_ACK_20261022.md and STATE.json after
actual allocation begins. Ops will verify observable live roles and give the user
the existing watch command. No new publication or audit just for this message.
'''
(OPS / 'MAIN_MESSAGE.txt').write_text(message, encoding='utf-8')
buffer_name = 'ops-advisory6-20261022'
subprocess.run(['tmux', 'load-buffer', '-b', buffer_name, '-'], input=message.encode('utf-8'), check=True)
subprocess.run(['tmux', 'paste-buffer', '-p', '-d', '-b', buffer_name, '-t', pane], check=True)
subprocess.run(['tmux', 'send-keys', '-t', pane, 'Enter'], check=True)
receipt = {
    'sent_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'recipient_project': PROJECT_NAME, 'recipient_pane': pane,
    'verified_current_path': cwd, 'packet': str(PACKET),
    'message_sha256': hashlib.sha256(message.encode()).hexdigest(),
    'operator_before_sha256': hashlib.sha256(before).hexdigest(),
    'operator_after_sha256': hashlib.sha256(operator.read_bytes()).hexdigest(),
    'delivery_means': 'native main tmux bracketed paste + Enter; no interruption',
    'two_dimensional_project_touched': False
}
(OPS / 'DELIVERY.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps(receipt, ensure_ascii=False, indent=2))
