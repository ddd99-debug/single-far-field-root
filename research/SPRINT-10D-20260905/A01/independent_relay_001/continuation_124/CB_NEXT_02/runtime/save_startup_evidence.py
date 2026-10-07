"""Append actual setup failure, read scope and visible human/dispatch lineage."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib

B=Path(__file__).resolve().parents[1]
R=B.parents[1];OLD=R/'continuation_123/CB_NEXT_01'
E=B/'execution_evidence';E.mkdir(exist_ok=True)
def save(name,v):
    f=E/name;assert not f.exists(),str(f)
    f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
save('SETUP_FAILURE001_AND_REPAIR.json',{
    'recorded_utc':datetime.now(timezone.utc).isoformat(),
    'actual_tool_chunk':'31934f','exit_code':1,
    'error':"AssertionError: fatal: path 'research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_123/CB_NEXT_01/ROOT_STATUS_AND_ARCHIVE.md' does not exist in '5efdebc2ad91c9ddda75912f0191c081dcde437f'",
    'failed_operation':'Read-only git show of an incorrectly named optional navigation file, before any mathematical request',
    'no_permission_or_mathematical_rejection':True,
    'repair':'Separate setup_stage_v002.py removes that non-existent optional name, retains all11 actual mandatory sources, allows only byte-equal already frozen setup inputs, and refuses a started entry.',
    'original_setup_preserved':'runtime/setup_stage.py',
    'repaired_setup_preserved':'runtime/setup_stage_v002.py',
    'actual_repaired_return_chunk':'2add06','repaired_exit_code':0,
    'T0_not_reset':True,'Goal_model_permission_configuration_changes':False})
save('USAGE_SAMPLE_START.json',{'stage':'CB-NEXT-02','source':'Actual read-only get_usage_limits return during first current status/input observation at10:50:51Z',
    'used_percent':0,'window_duration_minutes':10080,'window_resets_at':1791975050,
    'account_wide_not_stage_usage':True,'reset_or_purchase_by_this_stage':False,
    'private_account_credit_card_or_token_fields_exported':False})
paths=['RESULT.md','RESUME.md','topology_T028/review_packet002/STATEMENT.md','topology_T028/review_packet002/PROOF.md','topology_T028/review_packet002/DEPENDENCIES.md','topology_T028/CLARIFICATION_SCOPE_002.md','topology_T028/REVIEW_COVERAGE.md','topology_T028/CLAIM_VS_PRIORS.md','topology_T028/PHYSICAL_FOLLOWTHROUGH_BOUNDARY.md','topology_T028/RESUME.md','topology_T028/PAUSE_HANDOFF.md']
rows=[]
for name in paths:
    raw=(OLD/name).read_bytes();rows.append({'path':name,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'ROOT_read':'FULL','evidence_grade':'Prior fixed exact statement/proof or scoped navigation; not new acceptance'})
save('ROOT_REQUIRED_READ_SCOPE.json',{'at':datetime.now(timezone.utc).isoformat(),'mathematical_baseline':'5efdebc2ad91c9ddda75912f0191c081dcde437f','files':rows,'independent_review_originals_repeated':False,'later_author_derivations_not_yet_full_read':True,'new_verdict_inherited':False})
L=B/'PROMPT_LINEAGE';L.mkdir(exist_ok=True)
visible='''# Visible user authorization — CB-NEXT-02

Faithful transcription of the latest visible human request; not chat wire bytes,
hidden instructions, a private transcript or reconstructed historical prompts.

通过已连接的 GitHub 读取仓库：
ddd99-debug/single-far-field-root

固定任务提交：
fe1d77879d9bb78423e6cb0ac40450b328add1cf

主任务：
prompts/web_tasks/CB_NEXT_02/TASK.md

校验清单：
prompts/web_tasks/CB_NEXT_02/MANIFEST.json

核验任务原字节及清单，随后按主任务执行 CB-NEXT-02。
数学基线：
5efdebc2ad91c9ddda75912f0191c081dcde437f

沿同一拓扑 Goal 和原数学主控；先核验实际增量与在途。
读取任务不要求 checkout、reset 或合并网页任务分支。

保留本轮统一两平移排除及勘误，停止其自动扩写。
从真实原平面波场出发，研究完整候选壁及剩余全壁相位；
约化公式本身不算新机制，必须接到实际物理对象和几何预算。
不要求探索开始前已有逆或近根，也不以新外形替代构造依据。

提示词、实际派发、修订与任务—结果对应继续私有归档。
保留 C064、分叉、旧证据、canonical 和 PR91；
审批拒绝不绕过，按有限预算安全收尾，不自动下一批。
'''
f=L/'VISIBLE_USER_AUTHORIZATION.md';assert not f.exists();f.write_text(visible,encoding='utf-8',newline='\n')
raw=(B/'NATIVE_STAGE_PROMPT.md').read_bytes();dest=L/'ACTUAL_ROOT_NATIVE_DISPATCH.md';assert not dest.exists();dest.write_bytes(raw)
save('ROOT_DISPATCH_BINDING.json',{'native_thread':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','actual_turn':'01a11603-1830-7533-a4a9-78294502cde1','visible_prompt_path':'PROMPT_LINEAGE/ACTUAL_ROOT_NATIVE_DISPATCH.md','bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'requested_model':'gpt-6-astra','requested_effort':'max','Goal_status_separate':'paused','hidden_backend':'UNKNOWN','private_stream_items_exported':False})
print(json.dumps({'startup_failure_preserved':True,'actual_dispatch_bound':True,'mandatory_prior_read_scope_saved':len(rows),'private_exports':False}))
