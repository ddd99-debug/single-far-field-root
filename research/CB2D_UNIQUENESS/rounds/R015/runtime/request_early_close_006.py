"""Request the already armed independent R015 closure only after fixed delivery."""
from pathlib import Path
import json,datetime,hashlib,subprocess,time
root=Path(__file__).resolve().parents[1];runtime=root/'runtime'
clock=json.loads((runtime/'RUN_CLOCK.json').read_text(encoding='utf-8'))
pub=json.loads((root/'delivery/FINAL_MATH_005_PUBLICATION.json').read_text(encoding='utf-8'))
back=json.loads((root/'delivery/FINAL_MATH_005_REMOTE_READBACK.json').read_text(encoding='utf-8'))
assert back['all_equal'] and back['commit']==pub['commit']
assert time.time()<clock['hard_end_epoch'],'Do not recast an elapsed deadline as early closure'
assert json.loads((runtime/'DISPATCH_GATE.json').read_text(encoding='utf-8'))['status']=='OPEN_R015'
for folder in (runtime/'dispatches').iterdir():
 if not folder.is_dir() or not (folder/'DISPATCH.json').exists():continue
 assert (folder/'COMPLETION.json').exists() or (folder/'INTERRUPTION.json').exists(),folder.name
command=r"Get-CimInstance Win32_Process | Where-Object { $_.Name -in @('codex.exe','python.exe','python3.exe') -and $_.CommandLine -match 'rounds[\\/]R015[\\/]' -and ($_.CommandLine -match 'run_native\.py|mcp[\\/]server\.py' -or ($_.Name -eq 'codex.exe' -and $_.CommandLine -match ' exec ')) } | Select-Object ProcessId,ParentProcessId,CreationDate,Name,CommandLine | ConvertTo-Json -Depth 4"
probe=subprocess.run(['powershell','-NoProfile','-Command',command],capture_output=True,check=True,timeout=15)
models=json.loads(probe.stdout.decode('utf-8-sig')) if probe.stdout.strip() else []
if isinstance(models,dict):models=[models]
receipt={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Only this R015 native model wrappers and MCP server commands; no other-project process manipulation','matching_processes':models,'models_absent':not models,'query':command,'exit_code':probe.returncode}
target=runtime/'PRE_CLOSE_MODEL_ABSENCE_006.json';assert not target.exists();target.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
assert not models,'Do not end active mathematical work on a stage-completion assumption'
decision=root/'results/MATHEMATICAL_DISPOSITION_005.json';assert decision.is_file()
request={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'activation_id':clock['activation_id'],'reason':'Authorized bounded mathematical freeze after distinct actual attacks, personal main synthesis and nonleading challenge; fixed mathematical publication and exact remote readback complete','math_commit':pub['commit'],'math_disposition_sha256':hashlib.sha256(decision.read_bytes()).hexdigest(),'hard_end_unchanged':clock['hard_end_utc'],'quota_consumption_target':None,'request_only_not_pause_success':True,'next_round':None}
p=runtime/'EARLY_CLOSE_REQUEST.json';assert not p.exists();p.write_text(json.dumps(request,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'request_saved_at_utc':request['at_utc'],'models_absent':True,'await_actual_watchdog_pause_and_readback':True}))
