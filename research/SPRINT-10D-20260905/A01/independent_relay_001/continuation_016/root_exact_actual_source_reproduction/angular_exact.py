from pathlib import Path
import sys, json, importlib.util
sys.dont_write_bytecode=True
root=Path(__file__).resolve().parent
lane=root/'isolated/results/relay001/continuation_016_actual_source'
sys.path.insert(0,str(lane))
spec=importlib.util.spec_from_file_location('actual_source_exact_only',lane/'matched_source.py')
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
assert m.__name__!='__main__' and m.q.__name__!='__main__'
answer=m.exact_checks()
assert answer['exact_rational_identity_cases']==880
out=root/'isolated/logs/relay001/continuation_016_actual_source/angular_exact.json'
with out.open('x',encoding='utf-8') as f:f.write(json.dumps(answer,indent=2)+'\n')
print(json.dumps(answer,indent=2))
