from pathlib import Path
import subprocess,sys,json,datetime
root=Path(__file__).resolve().parents[1];runtime=root/'runtime'
dest=runtime/'FINAL_NATIVE_OBSERVATIONS_005.json';assert not dest.exists()
run=subprocess.run([sys.executable,'-X','utf8',str(runtime/'observe_native.py')],capture_output=True,check=True)
rows=[json.loads(x) for x in run.stdout.decode('utf-8').splitlines() if x.strip()]
assert len(rows)==14 and all(x['prompt_exact'] for x in rows)
for x in rows:
 folder=runtime/'dispatches'/x['stage']
 assert (folder/'COMPLETION.json').exists() or (folder/'INTERRUPTION.json').exists()
 if not (folder/'PUBLIC_TOOL_CALLS_AUDIT.json').exists():
  a=subprocess.run([sys.executable,'-X','utf8',str(runtime/'audit_public_calls.py'),x['stage']],capture_output=True,check=True)
dest.write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'observer_exit_code':run.returncode,'actual_stage_summaries':rows,'provider_weights':'UNKNOWN','private_reasoning_exported':False},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'stages':[{'stage':x['stage'],'ids':x['thread_ids'],'prompt_exact':x['prompt_exact'],'last_lifecycle':x['lifecycle'][-1]['type']} for x in rows]}))
