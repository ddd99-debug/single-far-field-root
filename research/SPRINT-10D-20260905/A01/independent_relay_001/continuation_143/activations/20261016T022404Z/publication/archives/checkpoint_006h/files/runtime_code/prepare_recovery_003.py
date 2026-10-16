from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,shutil
A=Path(__file__).resolve().parents[1];R=A/'runtime';M=A/'native/generation/results/c143'
s=(R/'native_controller_002.py').read_text(encoding='utf8')
s=s.replace('controller_recovery_002','controller_recovery_003').replace('ops_recovery_002','ops_recovery_003').replace('ACTUAL_RECOVERY_PROMPT_002.txt','ACTUAL_RECOVERY_PROMPT_003.txt').replace('owned_author_app_server_recovery_002','owned_author_app_server_recovery_003')
s=s.replace("state['turns'][-1]['id']=='01a14290-ac8a-7680-806f-ba477551d436'","state['turns'][-1]['id']=='01a143b0-b296-7261-8dca-dfc362264821'")
s=s.replace("role['recovery_count']=1","role['recovery_count']=2")
old=" r=rpc('account/rateLimits/read',{});lim=(r.get('rateLimitsByLimitId') or {}).get('codex') or r['rateLimits'];w=lim.get('primary')"
new=""" try:r=rpc('account/rateLimits/read',{})
 except RuntimeError as e:
  if str(e)!='RPC timeout account/rateLimits/read':raise
  log('METER_CONFIRMATIONS.jsonl',{'at':now(),'event':'readonly_quota_transport_timeout','action':'one immediate read-only confirmation with unchanged timeout; no model request, reset, paid fallback or permission bypass'})
  r=rpc('account/rateLimits/read',{})
 lim=(r.get('rateLimitsByLimitId') or {}).get('codex') or r['rateLimits'];w=lim.get('primary')"""
assert old in s;s=s.replace(old,new)
out=R/'native_controller_003.py';assert not out.exists() and not (R/'controller_recovery_003').exists()
compile(s,str(out),'exec');out.write_text(s,encoding='utf8')
P=M/'ops_recovery_003';P.mkdir()
shutil.copyfile(out,P/'native_controller_003.py')
prompt="""Continue the SAME C143 activation, SAME native author thread and preserved history after a second external interruption. NOT a new activation or a Goal resume. The controller's account/rateLimits/read RPC timed out at08:16:18 UTC; it sent native turn/interrupt and its app-server exited0. A separate official read-only account query at08:20 UTC confirmed same week1792660291,22% remaining, ordinary usage allowed. The controller verifies the last turn is actually interrupted and no old owned process remains before resuming this same thread. No permission refusal is retried or bypassed.

Original T0=2026-10-16T02:24:04.326263Z, hard end12:24:04.326263Z, freeze10:24, closeout11:54 unchanged. Remaining shared quota is22%, reserve gate5% unchanged; no consumption target. Max3 active roles including root, one native review. Old Goal paused, noPharos/C144/helper/self-review.

Packet006 ACTUALLY returned correct at08:13:48.085403Z, no critical_errors/gaps. Root bound all32 original/copy files, exact actual native request and response. Read results/c143/ACCEPTANCE_PACKET_006.json and review_006/ACTUAL_RESPONSE.json plus final/request/carrying binding. Run20261016T080344Z_50b8a150d005, freshcontext01a143bd-1d24-7be0-accd-820096b2956b; requestSHA1125f27053fe35c5d7f4fef7c3ff3039c6a82580b22bdf5f1958bfdb7e93665d. Scope only the three method countertests, no T_Q1/CB, actual singularity, new competitor class, or later-source/branch law. No review is now in flight. Preserve006 bytes and all old refusals/interruptions.

Candidate006 has actually been privately archived and every path read back at6013b9f67df81a99c19022ae24a056aba3e5cec5, prefix continuation_143/activations/20261016T022404Z/publication/archives/candidate006/. Actual acceptance is in an incremental archive being prepared. This is not a mathematical promotion.

Resume your specific canonical Wick/timelike-quartic actual-source growth calculation from the interrupted reasoning; do not redo the packet006 proof or old baselines. Pay all source incidences and planar patches, distinguish canonical field from the zero-wall continuation, and identify whether any NEW original-D constraint actually follows. Merely recovering the old full-product failure on another curve is calibration. Root note COORDINATOR_ODD_RETURN_TEST_037.md remains author exploration: interior resonances prevent an automatic whole-source odd-return contradiction; it is not a proposed main theorem.

Six-hour confluence due08:24:04: save concrete equations, what is established on the SAME actual field, the first open arrow, and next substantive step. Prepare current RESULT/RESUME while continuing, to allow resource-safe closeout; at10% prioritize complete mathematical closeout before any new long model turn. Do not claim wall-source singularity or CB failure from a method countertest. Root will own all review/publication. This recovery is coordinator implementation of the original user authorization, not a new human instruction.
"""
(A/'ACTUAL_RECOVERY_PROMPT_003.txt').write_text(prompt,encoding='utf8');(P/'ACTUAL_RECOVERY_PROMPT_003.md').write_text(prompt,encoding='utf8')
decision={'at':datetime.now(timezone.utc).isoformat(),'activation_id':'C143_20261016T022404Z','action':'same interrupted thread recovery, original clock','reason':'read-only quota RPC transport timeout; actual official independent account read confirms same original period, ordinary usage allowed,22% remaining','permission_refusal_retried':False,'hard_end_changed':False,'quota_threshold_changed':False,'new_goal_created':False,'old_goal_resumed':False,'new_activation':False,'all_prior_records_preserved':True,'code_sha256':hashlib.sha256(out.read_bytes()).hexdigest()}
(P/'RECOVERY_DECISION.json').write_text(json.dumps(decision,indent=2)+'\n',encoding='utf8')
print(json.dumps(decision))

