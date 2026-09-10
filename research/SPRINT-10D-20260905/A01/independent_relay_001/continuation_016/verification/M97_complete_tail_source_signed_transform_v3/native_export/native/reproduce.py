"""Recover only accompanying computational files, then execute V3 unchanged.
No mathematical proof is split or rewritten by this utility.
"""
from pathlib import Path
import sys, json, hashlib, subprocess, datetime

RUN=Path(__file__).resolve().parent
PROMPT=(RUN/'prompt.md').read_bytes()
PY=Path('C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe')
def h(b): return hashlib.sha256(b).hexdigest()
def accompanying(name, occurrence=0):
    marker=('# Complete accompanying file: '+name).encode()
    starts=[]; p=0
    while True:
        p=PROMPT.find(marker,p)
        if p<0: break
        starts.append(p); p+=len(marker)
    p=starts[occurrence]
    p=PROMPT.index(b'```',p)
    p=PROMPT.index(b'\n',p)+1
    end=PROMPT.index(b'\n```',p)
    return PROMPT[p:end+1]
def write_new(path,b):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('xb') as f: f.write(b)

STAGED=RUN/'computational_inputs'
for name in ['FULL_REPRODUCTION_BYTES_V3.json','decode_reproduction_v3.py']:
    write_new(STAGED/name,accompanying(name))
LOG=RUN/'reproduction_logs'; LOG.mkdir(exist_ok=False)
ROOT=RUN/'binary_reproduction_v3'
receipts=[]
def execute(label,args,cwd=None):
    command=[str(PY),'-X','utf8','-B']+[str(a) for a in args]
    started=datetime.datetime.now(datetime.timezone.utc).isoformat()
    p=subprocess.run(command,cwd=cwd,capture_output=True)
    write_new(LOG/(label+'.stdout'),p.stdout)
    write_new(LOG/(label+'.stderr'),p.stderr)
    receipts.append({'label':label,'command':command,'cwd':str(cwd),'started_utc':started,
                     'exit_code':p.returncode,'stdout_bytes':len(p.stdout),'stderr_bytes':len(p.stderr)})
    if p.returncode: raise RuntimeError(label+' failed; see raw logs')
    return p.stdout

execute('decode',[STAGED/'decode_reproduction_v3.py','--bundle',STAGED/'FULL_REPRODUCTION_BYTES_V3.json','--new-root',ROOT])
bundle=json.loads((STAGED/'FULL_REPRODUCTION_BYTES_V3.json').read_bytes())
for x in bundle['files']:
    raw=(ROOT/x['path']).read_bytes()
    assert len(raw)==x['bytes'] and h(raw)==x['sha256']

actual=ROOT/'results/relay001/continuation_016_actual_source'
signed=ROOT/'results/relay001/continuation_016_signed_transform'
rootcheck=ROOT/'root_multiplier/continuation_016/root_multiplier_crosscheck'
adaptations=[]
for name in ['certify_blocks.py','matched_source.py','quadratic_base.py','algebra_checks.py']:
    a=(actual/name).read_bytes(); b=(signed/name).read_bytes()
    old=b'continuation_016_actual_source'; new=b'continuation_016_signed_transform'
    assert a.count(old)==1 and a.replace(old,new)==b
    adaptations.append({'name':name,'exactly_one_lane_name_replacement':True,'actual_sha256':h(a),'signed_sha256':h(b)})

comparisons=[]
def compare(label,output,name,occurrence=0,ignore_paths=False):
    expected=accompanying(name,occurrence)
    write_new(STAGED/(label+'.supplied.json'),expected)
    raw=Path(output).read_bytes(); a=json.loads(raw); b=json.loads(expected)
    metadata=[]
    if ignore_paths:
        for key in a['source_bindings']:
            aa=a['source_bindings'][key]; bb=b['source_bindings'][key]
            metadata.append({'field':'source_bindings.'+key+'.path','new':aa['path'],'supplied':bb['path']})
            aa=dict(aa); bb=dict(bb); aa.pop('path');bb.pop('path');assert aa==bb
        a=dict(a);b=dict(b);a.pop('source_bindings');b.pop('source_bindings')
    assert a==b,(label,'parsed data mismatch')
    comparisons.append({'label':label,'all_json_values_equal_except_listed_metadata':True,
                        'metadata_differences':metadata,'raw_bytes_equal_to_prompt_file':raw==expected,
                        'output_bytes':len(raw),'output_sha256':h(raw),'supplied_prompt_bytes':len(expected),'supplied_prompt_sha256':h(expected)})

execute('actual_m02',[actual/'certify_blocks.py','02'],actual)
compare('actual_m02',ROOT/'logs/relay001/continuation_016_actual_source/block_02_certificate.json','block_02_certificate.json',0)
angular=execute('actual_angular',['-c','import json,matched_source; print(json.dumps(matched_source.exact_checks(),indent=2))'],actual)
expected=json.loads(accompanying('ANGULAR_EXACT_OBSERVATION.json'))
write_new(STAGED/'ANGULAR_EXACT_OBSERVATION.supplied.json',accompanying('ANGULAR_EXACT_OBSERVATION.json'))
data=json.loads(angular)
if data!=expected:
    assert data==expected.get('angular'),('angular mismatch',list(expected))
comparisons.append({'label':'actual_angular','all_angular_values_equal':True,'data':data})
execute('actual_algebra',[actual/'algebra_checks.py'],actual)
compare('actual_algebra',ROOT/'logs/relay001/continuation_016_actual_source/algebra_checks.json','algebra_checks.json')
for label,script,args,out,name,occ in [
    ('signed_m02','certify_blocks.py',['02'],'block_02_certificate.json','block_02_certificate.json',1),
    ('signed_radial_head','radial_head_check.py',[],'radial_head_check.json','radial_head_check.json',0),
    ('signed_transform','transform_checks.py',[],'transform_checks.json','transform_checks.json',0),
    ('signed_reduction','reduction_checks.py',[],'reduction_checks.json','reduction_checks.json',0)]:
    execute(label,[signed/script]+args,signed)
    compare(label,ROOT/'logs/relay001/continuation_016_signed_transform'/out,name,occ)
execute('root_exact',[rootcheck/'exact_check.py'],rootcheck)
compare('root_exact',LOG/'root_exact.stdout','exact_output.json',ignore_paths=True)
execute('root_decay',[rootcheck/'decay_check.py'],rootcheck)
compare('root_decay',LOG/'root_decay.stdout','decay_output.json')
result={'scope':'Fresh exact arithmetic reproduction only; not an infinite mathematical proof.',
        'python':str(PY),'python_sha256':h(PY.read_bytes()),'prompt_sha256':h(PROMPT),
        'decoded_files':[{k:x[k] for k in ('path','kind','bytes','sha256')} for x in bundle['files']],
        'source_adaptations':adaptations,'executions':receipts,'comparisons':comparisons}
write_new(RUN/'REPRODUCTION_REPORT.json',(json.dumps(result,indent=2)+'\n').encode())
print(json.dumps({'decoded':len(bundle['files']),'successful_runs':len(receipts),'comparisons':comparisons},indent=2))
