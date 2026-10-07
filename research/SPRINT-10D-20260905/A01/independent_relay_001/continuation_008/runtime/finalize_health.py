"""Finalize only this new health packet, preserving the initial diagnostic evidence."""
from pathlib import Path
import hashlib,json,os,subprocess
from datetime import datetime,timezone

out=Path(__file__).resolve().parent
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
health=out/'HEALTH.json';old_hash=h(health);record=json.loads(health.read_text(encoding='utf-8'))
retry=json.loads((out/'HORIZON_DOCTOR_NATIVE_RETRY.json').read_text(encoding='utf-8'))
assert retry['completion_exit_code']==0
text=''.join(x['output'] for x in retry['chunks'])
text=text[text.index('[OK] Rethlas verifier 8092:'):]
assert all(x in text for x in ['v0.1.5','codex-cli 0.153.2','Lean (version 4.34.0-rc2','HORIZON_CONFIG_FAIL_CLOSED_OK','ALL_HANDOFF_HASHES_OK','"allow_launch_tasks": false','"allow_launch_runs": false'])
(out/'horizon_doctor.native.stdout.txt').write_text(text,encoding='utf-8')
record['horizon_doctor']={'exit_code':0,'completion_observed':True,'horizon_version':'0.1.5','codex_cli_version':'0.153.2','native_retry_record':'HORIZON_DOCTOR_NATIVE_RETRY.json','complete_decoded_output':'horizon_doctor.native.stdout.txt','shell':'Existing bundled PowerShell 7','permissions':{'allow_launch_tasks':False,'allow_launch_runs':False,'max_parallel_sessions':0},'config_check':'HORIZON_CONFIG_FAIL_CLOSED_OK','old_handoff_evidence_check':'ALL_HANDOFF_HASHES_OK','first_wrapper_invocation':{'record':'HORIZON_DOCTOR_INVOCATION.json','exit_code':0,'full_doctor_output_observed':False,'description':'Windows PowerShell 5.1 invocation returned only preliminary health/mapping output. It was not accepted as evidence that all native subchecks completed. The unchanged existing launcher was rerun through the actual PowerShell 7 shell and its complete output and terminal zero exit were observed.'},'verifier_health_note':'The existing doctor checks 8092; required 8093 was checked independently by GET /health. No verify request sent.','formalization':'NOT_RUN','new_task_or_run_started':False}
record['old_process_live_observation']['windows_initial_broad_scan']='WINDOWS_PROCESS_SNAPSHOT.json'
record['old_process_live_observation']['windows']=json.loads((out/'WINDOWS_PROCESS_REFINED.json').read_text(encoding='utf-8'))
record['old_process_live_observation']['no_matching_live_process_observed']=not record['old_process_live_observation']['windows']['matches'] and not record['old_process_live_observation']['wsl']['matches']
wsl=record['actual_wsl_components'];actual=wsl['horizon_actual'];actual_head=actual['commands']['head']['stdout'].strip(); upstream=next(x.split()[0] for x in actual['upstream']['stdout'].splitlines() if x.endswith('\tHEAD') and not x.startswith('ref:'))
record['horizon_actual_wsl_summary']={'head':actual_head,'upstream_head':upstream,'head_matches_upstream':actual_head==upstream,'branch':actual['commands']['branch']['stdout'].strip(),'clean_at_initial_observation':not actual['commands']['status']['stdout'].strip(),'version':'0.1.5'}
record['lean']={'version_output':wsl['lean_version']['stdout'].strip(),'version_command_exit_code':wsl['lean_version']['exit_code'],'lake_version_output':wsl['lake_version']['stdout'].strip(),'mathlib_actual_head':wsl['mathlib_actual']['commands']['head']['stdout'].strip(),'mathlib_manifest_revision':record['mathlib_manifest']['rev'],'mathlib_actual_matches_manifest':wsl['mathlib_actual']['commands']['head']['stdout'].strip()==record['mathlib_manifest']['rev'],'mathlib_checkout_state':'detached HEAD, clean','theorem_build':'NOT_RUN','axiom_audit':'NOT_RUN'}
record['model_configuration_evidence']='MODEL_CONFIGURATION_CHECK.json'
record['effective_backend']='UNVERIFIED'
env=dict(os.environ,GIT_OPTIONAL_LOCKS='0',GIT_TERMINAL_PROMPT='0',GIT_NO_LAZY_FETCH='1',GIT_NO_REPLACE_OBJECTS='1')
for key in ('GIT_DIR','GIT_WORK_TREE','GIT_COMMON_DIR','GIT_INDEX_FILE','GIT_OBJECT_DIRECTORY','GIT_ALTERNATE_OBJECT_DIRECTORIES','GIT_NAMESPACE'):env.pop(key,None)
cmd=['git','-c','core.fsmonitor=false','-C','C:/Users/dell/src/Rethlas','status','--porcelain=v1','--untracked-files=no']
p=subprocess.run(cmd,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=30);assert p.returncode==0
tracked=p.stdout.decode('utf-8').splitlines();summary=json.loads((out/'RETHLAS_STATUS_SUMMARY.json').read_text(encoding='utf-8'));assert tracked==summary['tracked_dirty_entries']
post={'utc':datetime.now(timezone.utc).isoformat(),'argv':cmd,'exit_code':p.returncode,'tracked_status':tracked,'matches_initial_tracked_status':True,'status_raw_sha256':hashlib.sha256(p.stdout).hexdigest(),'no_changes_made':True}
(out/'RETHLAS_TRACKED_FINAL_CHECK.json').write_text(json.dumps(post,indent=2)+'\n',encoding='utf-8')
record['rethlas_preexisting_dirty_state_preserved']={'tracked_changes':len(tracked),'tracked_status_same_after_checks':True,'untracked_path_count_observed':summary['untracked_entries_count'],'untracked_files_not_modified_or_cleaned':True,'full_status_hash_and_count_record':'RETHLAS_STATUS_SUMMARY.json'}
workspace=Path('G:/AI4Math/horizon-conjecture-lab')
after={'skill_sha256':h(Path('C:/Users/dell/.codex/skills/rh-workflow/SKILL.md')),'launcher_sha256':h(Path('C:/Users/dell/src/dongbin-ai4math-workflow/scripts/run_horizon_conjecture_lab.ps1')),'config_sha256':h(workspace/'config.yaml'),'lake_manifest_sha256':h(workspace/'lake-manifest.json'),'lean_toolchain_sha256':h(workspace/'lean-toolchain')}
record['read_only_config_hashes_after_native_doctor']=after;record['config_and_launch_files_unchanged']=after==record['read_only_config_hashes_before'];assert record['config_and_launch_files_unchanged']
record['observed_utc']=datetime.now(timezone.utc).isoformat();record['health_status']='READY_WITH_PREEXISTING_RETHLAS_MODIFICATIONS_PRESERVED'
record['scope']='Environment/versions/live-process checks only; no mathematics or original-Goal verdict.'
health.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(out/'HEALTH_REFINEMENT.json').write_text(json.dumps({'before_health_sha256':old_hash,'after_health_sha256':h(health),'refinements':['Classified broad c007 substring matches as WebView IDs using live arguments and a refined live query.','Observed complete unchanged native launcher doctor through actual PowerShell 7; preserved earlier incomplete-output invocation.','Summarized actual Lean/mathlib and WSL Horizon versions; retained effective_backend UNVERIFIED.','Rechecked tracked Rethlas status and five environment configuration hashes unchanged.'],'old_evidence_files_preserved':True},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'health_sha256':h(health),'health_status':record['health_status'],'no_old_matching_live_process':record['old_process_live_observation']['no_matching_live_process_observed'],'doctor_exit_code':record['horizon_doctor']['exit_code'],'mathlib_matches':record['lean']['mathlib_actual_matches_manifest'],'config_unchanged':record['config_and_launch_files_unchanged']},indent=2))
