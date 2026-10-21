from pathlib import Path
from datetime import datetime, timezone
import contextlib, io, json, hashlib, subprocess, sys
import numpy as np

A=Path(__file__).resolve().parents[2]
O=A/'native/generation/results/c157'
ps="""$p=Get-Process -Id 49588 -ErrorAction Stop; [pscustomobject]@{pid=$p.Id; creation_time_100ns=$p.StartTime.ToUniversalTime().ToFileTimeUtc(); modules=@($p.Modules | Where-Object { $_.FileName -match 'numpy|openblas|multiarray' } | ForEach-Object { [pscustomobject]@{name=$_.ModuleName; path=$_.FileName} })} | ConvertTo-Json -Depth 5 -Compress"""
p=subprocess.run(['powershell','-NoProfile','-Command',ps],capture_output=True,text=True,check=True)
v=json.loads(p.stdout)
assert v['pid']==49588 and v['creation_time_100ns']==134370313343703455
for row in v['modules']:
    row['sha256']=hashlib.sha256(Path(row['path']).read_bytes()).hexdigest()
s=io.StringIO()
with contextlib.redirect_stdout(s):
    np.show_config()
    np.show_runtime()
out={'at':datetime.now(timezone.utc).isoformat(),'activation_id':'C157_20261021T031027Z',
 'kind':'READ_ONLY_LOADED_LIBRARY_IDENTITY','owned_computation':v,
 'metadata_reader_python':sys.executable,'numpy_version':np.__version__,
 'numpy_report':s.getvalue(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'configuration_or_running_evaluator_changed':False,'new_scattering_computation':False,
 'scope':'Runtime identity only. This is not independent mathematical acceptance or a formal hardware proof. The certificate separately states IEEE basic-operation/sqrt and classical dot-product arithmetic premises. The metadata does not by itself establish those premises.'}
target=O/'FREQUENCY_ARITHMETIC_RUNTIME_014.json'
assert not target.exists()
target.write_bytes((json.dumps(out,indent=2)+'\n').encode())
print(json.dumps({'path':str(target),'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'modules':len(v['modules']),'numpy_version':np.__version__}))
