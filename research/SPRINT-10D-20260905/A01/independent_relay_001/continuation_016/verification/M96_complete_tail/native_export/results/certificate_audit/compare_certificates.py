"""Exhaustive typed comparison of every supplied and freshly generated JSON leaf."""
from pathlib import Path
import hashlib
import json
import sys

base=Path(__file__).resolve().parent
provided_path=base/'supplied_certificate.json'
fresh_path=base/'verifier_root/logs/relay001/continuation_016_tail_attack/block_02_certificate.json'
provided=json.loads(provided_path.read_bytes())
fresh=json.loads(fresh_path.read_bytes())
diffs=[]
matches=[]
def compare(a,b,path='$'):
    if type(a) is not type(b):
        diffs.append({'path':path,'supplied':a,'fresh':b,'kind':'type'})
    elif isinstance(a,dict):
        if set(a)!=set(b): diffs.append({'path':path,'supplied_keys':sorted(a),'fresh_keys':sorted(b),'kind':'keys'})
        for k in sorted(set(a)&set(b)): compare(a[k],b[k],path+'.'+k)
    elif isinstance(a,list):
        if len(a)!=len(b): diffs.append({'path':path,'supplied_length':len(a),'fresh_length':len(b),'kind':'length'})
        for i,(v,w) in enumerate(zip(a,b)): compare(v,w,f'{path}[{i}]')
    elif a!=b: diffs.append({'path':path,'supplied':a,'fresh':b,'kind':'value'})
    else: matches.append(path)
compare(provided,fresh)
report={
    'comparison':'recursive typed comparison of all dict keys, array lengths and scalar leaves',
    'matched_scalar_leaf_count':len(matches),
    'differences':diffs,
    'all_mathematical_values_identical':all(d['path'] in ('$.source_sha256','$.python') for d in diffs),
    'source_hash_identical':provided['source_sha256']==fresh['source_sha256'],
    'interpreter_metadata_identical':provided['python']==fresh['python'],
    'supplied_json_sha256':hashlib.sha256(provided_path.read_bytes()).hexdigest(),
    'fresh_json_sha256':hashlib.sha256(fresh_path.read_bytes()).hexdigest(),
    'matching_leaf_paths':matches,
    'comparison_interpreter':sys.version,
}
(base/'comparison.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k!='matching_leaf_paths'},indent=2))
