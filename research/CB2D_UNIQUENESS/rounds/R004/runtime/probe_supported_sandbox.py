import json,subprocess
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent;G=R/'native/generation'
exe=r'C:\Users\dell\AppData\Roaming\npm\node_modules\@openai\codex\node_modules\@openai\codex-win32-x64\vendor\x86_64-pc-windows-msvc\bin\codex.exe'
py=r'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe'
cmd=[exe,'sandbox','-c','sandbox_mode="workspace-write"','-c','windows.sandbox="unelevated"','-C',str(G),'--',py,'-c',"from pathlib import Path; Path('runtime/SANDBOX_WRITE_PROBE.txt').write_text('round-scoped sandbox write probe\\n'); print('WORKSPACE_WRITE_OK')"]
request={'at_utc':datetime.now(timezone.utc).isoformat(),'argv':cmd,'source':'Installed help + official https://developers.openai.com/zh-Hans/docs/config-file/config-basic','scope':'Restricted-token native sandbox, round-local test only; no model, no global config change, no bypass'}
(R/'SUPPORTED_SANDBOX_PROBE_REQUEST.json').write_text(json.dumps(request,indent=2)+'\n',encoding='utf-8')
p=subprocess.run(cmd,cwd=G,capture_output=True,timeout=45)
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'exit_code':p.returncode,'stdout':p.stdout.decode(errors='replace'),'stderr':p.stderr.decode(errors='replace'),'round_local_file_exists':(G/'runtime/SANDBOX_WRITE_PROBE.txt').exists()}
(R/'SUPPORTED_SANDBOX_PROBE_RETURN.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8');print(json.dumps(receipt))
