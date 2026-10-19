from pathlib import Path
import json,subprocess,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
assert (R/'WATCHDOG_FINISHED.json').is_file()
prefix=str(ROOT/'native').lower()
script="$prefix='"+prefix.replace("'","''")+"'; $items=@(Get-CimInstance Win32_Process | Where-Object { $_.Name -in @('codex.exe','python.exe','pythonw.exe','node.exe') -and $_.CommandLine -and $_.CommandLine.Replace([char]47,[char]92).ToLowerInvariant().Contains($prefix) } | Select-Object ProcessId,ParentProcessId,Name,CommandLine,@{Name='CreatedUtc';Expression={$_.CreationDate.ToUniversalTime().ToString('o')}}); ConvertTo-Json -InputObject $items -Depth 4 -Compress"
x=subprocess.run(['powershell','-NoProfile','-Command',script],capture_output=True,timeout=30);x.check_returncode()
items=json.loads(x.stdout.decode('utf-8-sig'))
report={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Read-only process inventory filtered to this R009 native directory and native executable names; no other process commands exported','matches':items,'any_matched_native_process':bool(items),'mutations':[],'stderr':x.stderr.decode(errors='replace')}
with (R/'NATIVE_PROCESS_POST_CLOSE.json').open('x',encoding='utf-8') as f:json.dump(report,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'matched_native_processes':len(items),'none':not items}))
assert not items,'Investigate only actual R009 identities; never kill unrelated processes.'
