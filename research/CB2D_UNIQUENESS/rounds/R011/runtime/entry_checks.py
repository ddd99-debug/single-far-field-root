from pathlib import Path
import json,subprocess,datetime,hashlib,shutil
ROOT=Path(__file__).resolve().parents[1]; R=ROOT/'runtime'; REPO=ROOT.parents[3]
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def put(p,o):
 with p.open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
b=json.loads((REPO/'research/CB2D_UNIQUENESS/rounds/R001/runtime/PROJECT_BINDING.json').read_text(encoding='utf-8'))
put(R/'ORIGINAL_PROJECT_BINDING_READ.json',{'at_utc':now(),'source':'R001/runtime/PROJECT_BINDING.json','binding':b})
prefix=str(REPO).lower()
script="$prefix='"+prefix.replace("'","''")+"'; $items=@(Get-CimInstance Win32_Process | Where-Object { $_.Name -in @('codex.exe','python.exe','pythonw.exe','node.exe') -and $_.CommandLine -and $_.CommandLine.Replace([char]47,[char]92).ToLowerInvariant().Contains($prefix) } | Select-Object ProcessId,ParentProcessId,Name,CommandLine,@{Name='CreatedUtc';Expression={$_.CreationDate.ToUniversalTime().ToString('o')}}); ConvertTo-Json -InputObject $items -Depth 4 -Compress"
p=subprocess.run(['powershell','-NoProfile','-Command',script],capture_output=True,timeout=30);p.check_returncode()
items=json.loads(p.stdout.decode('utf-8-sig'))
put(R/'ENTRY_OWNED_PROCESS_INVENTORY.json',{'at_utc':now(),'scope':'Only processes referencing the existing CB2D checkout; no unrelated process command lines exported','matches':items,'mutation':False})
unexpected=[i for i in items if i['ProcessId'] not in {__import__('os').getpid()} and ('run_native.py' in i.get('CommandLine','') or ('codex' in i['Name'] and 'exec' in i.get('CommandLine','')))]
assert not unexpected,unexpected
problem=subprocess.check_output(['git','show','e09834271dda414b5171718e181b43a9f15e1150:research/CB2D_UNIQUENESS/PROBLEM.md'],cwd=REPO)
assert hashlib.sha256(problem).hexdigest()=='6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876'
put(R/'ENTRY_BINDING_CHECK.json',{'at_utc':now(),'problem_sha256':hashlib.sha256(problem).hexdigest(),'problem_bytes':len(problem),'same_problem_id':'cb2d/CB2D-R001-20261016','native_main':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','goal':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','native_main_readback':'control_probe_read/READ_RESULTS.json','original_binding_readback':'ORIGINAL_PROJECT_BINDING_READ.json','own_model_processes':0,'new_main_or_goal':False})
shutil.copyfile(ROOT.parent/'R010/runtime/record_health_completion_001.py',R/'record_health_completion_001.py')
print(json.dumps({'identity_check':'PASS','own_models_inflight':len(unexpected),'processes_in_checkout':len(items)}))
