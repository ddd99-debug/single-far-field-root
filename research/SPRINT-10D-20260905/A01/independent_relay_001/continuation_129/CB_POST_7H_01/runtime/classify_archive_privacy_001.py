from pathlib import Path
import hashlib,json,importlib.util
from types import SimpleNamespace
B=Path(__file__).resolve().parents[1]
P=B.parents[1]/'continuation_097/native/generation/results/c018_topology/T034'
spec=importlib.util.spec_from_file_location('privacy',B/'runtime/publication/cb_post_7h_01_contract.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
def need(ok,msg):
    if not ok:raise AssertionError(msg)
bad=[]
for f in sorted(P.rglob('*')):
    if not f.is_file():continue
    try:p.privacy_guard(SimpleNamespace(need=need),f,f.read_bytes())
    except AssertionError as e:
        bad.append({'path':f.relative_to(P).as_posix(),'bytes':f.stat().st_size,
                    'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'reason':str(e)})
print(json.dumps({'native_archive_exclusions':bad},ensure_ascii=False,indent=2))
