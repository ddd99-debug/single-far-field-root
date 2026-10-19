from pathlib import Path
import os,json,subprocess,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';C=R/'resumption_001'
assert (C/'WATCHDOG_FINISHED.json').is_file(),'Only final read-only audit after independent controller finish'
query='Get-CimInstance Win32_Process | Select-Object ProcessId,ParentProcessId,CreationDate,CommandLine | ConvertTo-Json -Compress'
x=subprocess.run(['powershell','-NoProfile','-Command',query],capture_output=True,timeout=30);x.check_returncode()
allrows=json.loads(x.stdout.decode('utf-8-sig'));byid={p['ProcessId']:p for p in allrows};excluded={os.getpid()};p=os.getpid()
while p in byid:
 p=byid[p]['ParentProcessId']
 if p in excluded:break
 excluded.add(p)
prefix=str(ROOT).replace('\\','/').lower();owned=[]
for p in allrows:
 if p['ProcessId'] in excluded:continue
 command=(p.get('CommandLine') or '').replace('\\','/').lower()
 if prefix in command:owned.append(p)
out=C/'FINAL_OWNED_PROCESS_AUDIT_006.json';assert not out.exists()
record={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'method':'Actual Windows process inventory; retain only exact R008 path matches, excluding this read-only inspector and its ancestors','matched_processes':owned,'own_path_matches_remaining':len(owned),'no_other_project_processes_returned':True,'mutation':False,'limitation':'Native/provider lifecycle receipts separately control cancellation status; no inference about provider jobs from local absence alone'}
out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,ensure_ascii=False));assert not owned,'Inspect known-owned leftovers without touching unrelated processes'
