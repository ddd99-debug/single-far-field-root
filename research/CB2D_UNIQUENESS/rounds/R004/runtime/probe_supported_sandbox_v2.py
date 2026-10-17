import json,subprocess
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent;G=R/'native/generation'
old=json.loads((R/'SUPPORTED_SANDBOX_PROBE_REQUEST.json').read_text());cmd=old['argv'];cmd[2:2]=['--permission-profile',':workspace']
(R/'SUPPORTED_SANDBOX_PROBE_V2_REQUEST.json').write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'argv':cmd,'basis':'Actual installed sandbox CLI explicitly requires a named permissions profile; documented built-in :workspace.'},indent=2)+'\n',encoding='utf-8')
p=subprocess.run(cmd,cwd=G,capture_output=True,timeout=45)
r={'at_utc':datetime.now(timezone.utc).isoformat(),'exit_code':p.returncode,'stdout':p.stdout.decode(errors='replace'),'stderr':p.stderr.decode(errors='replace'),'round_local_file_exists':(G/'runtime/SANDBOX_WRITE_PROBE.txt').exists()}
(R/'SUPPORTED_SANDBOX_PROBE_V2_RETURN.json').write_text(json.dumps(r,indent=2)+'\n',encoding='utf-8');print(json.dumps(r))
