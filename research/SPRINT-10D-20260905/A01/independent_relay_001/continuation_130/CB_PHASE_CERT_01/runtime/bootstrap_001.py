from pathlib import Path
from datetime import datetime, timezone
import hashlib,json
R=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001')
old=R/'continuation_129/CB_POST_7H_01'
B=R/'continuation_130/CB_PHASE_CERT_01'
def save(p,v):
    assert not p.exists(), str(p)
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
task=B/'input/USER_TASK_ORIGINAL.md'
data=task.read_bytes()
assert data.startswith('执行 CB-PHASE-CERT-01'.encode('utf-8'))
assert data.endswith('审批拒绝不绕过，不自动启动下一批。\n'.encode('utf-8'))
data=data[:-1]
task.write_bytes(data)
save(B/'input/INPUT_MANIFEST.json',{'stage':'CB-PHASE-CERT-01','source':'direct current human message; NO_WEB_COPY','encoding':'UTF-8 without BOM; LF; no final LF','transport_raw_bytes':'NOT_EXPOSED; this is the complete displayed message body saved with explicit encoding','file':'input/USER_TASK_ORIGINAL.md','bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'mathematical_baseline':'718402648a8f694b6d74fa066d781e70dd68c4e0'})
objective=(old/'CURRENT_GOAL_OBJECTIVE.md').read_bytes()
(B/'CURRENT_GOAL_OBJECTIVE.md').write_bytes(objective)
save(B/'runtime/WINDOW_001.json',{'stage':'CB-PHASE-CERT-01','T0_utc':'2026-10-08T05:35:53Z','HARD_END_utc':'2026-10-08T07:35:53Z','merge_checkpoint_utc':'2026-10-08T06:15:53Z','math_safe_close_target_utc':'2026-10-08T06:58:00Z','native_main':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','same_topology_Goal':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','max_active_contexts':4,'request_model':'gpt-6-astra','request_reasoning_effort':'ultra','actual_backend_model':'UNKNOWN','Fast':'UNCONFIRMED_NOT_CHANGED','old_unselected_CB_3H_HALF_01':'NOT_EXECUTED','inherited_quota_consumption_goal':False,'new_Goals':0,'automatic_next_batch':False})
src=old/'runtime/start_goal_read_001.py'
s=src.read_text(encoding='utf-8').replace('continuation_128/CB_7H_01','continuation_129/CB_POST_7H_01').replace('01a1183a-dd4e-76e0-94c1-d313409ce80f','01a11998-6517-78e2-b64f-f6342a004be7').replace('cb_post7h01_start_goal_read','cb_phase_cert01_start_goal_read')
assert not (B/'runtime/start_goal_read_001.py').exists()
(B/'runtime/start_goal_read_001.py').write_text(s,encoding='utf-8',newline='\n')
H=B/'runtime/publication';H.mkdir()
src=old/'runtime/publication/read_snapshot.py'
s=src.read_text(encoding='utf-8').replace('continuation_129/CB_POST_7H_01/runtime/publication','continuation_130/CB_PHASE_CERT_01/runtime/publication').replace("base='b745d6a2764287594f39b27269f88a81f9a5359c'","base='718402648a8f694b6d74fa066d781e70dd68c4e0'").replace('archive/a01-cb-post-7h-01-20261008','archive/a01-cb-phase-cert-01-20261008').replace('refs/heads/archive/a01-cb-7h-01-20261008','refs/heads/archive/a01-cb-post-7h-01-20261008').replace('CB-POST-7H-01','CB-PHASE-CERT-01')
(H/'read_snapshot.py').write_text(s,encoding='utf-8',newline='\n')
save(B/'runtime/READONLY_ADAPTER_PROVENANCE_001.json',{'at':datetime.now(timezone.utc).isoformat(),'sources':[{'path':str(old/'runtime/start_goal_read_001.py'),'sha256':hashlib.sha256((old/'runtime/start_goal_read_001.py').read_bytes()).hexdigest()},{'path':str(old/'runtime/publication/read_snapshot.py'),'sha256':hashlib.sha256((old/'runtime/publication/read_snapshot.py').read_bytes()).hexdigest()}],'changes':'current stage path, previous completed turn and readback binding, current fixed baseline and new private additive archive ref only','configuration_or_permission_changes':False})
print(json.dumps(json.loads((B/'input/INPUT_MANIFEST.json').read_bytes()),ensure_ascii=False))
