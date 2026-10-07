"""Run decoded, unchanged submitted sources and compare complete evidence."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, subprocess, sys

run=Path(__file__).resolve().parent
tree=run/'reproduction'
rawlogs=run/'fresh_raw_logs';rawlogs.mkdir(exist_ok=False)
actual=tree/'results/relay001/continuation_016_actual_source'
signed=tree/'results/relay001/continuation_016_signed_transform'
root=tree/'root_multiplier/continuation_016/root_multiplier_crosscheck'
given=run/'submitted_companions'
def sha(b):return hashlib.sha256(b).hexdigest()
expected={
 'actual_block_02_certificate.json':(125460,'7dfe6350e70cb77a6b6d0450755a66b6291be9cba954c2651d1c0f53f1445472'),
 'actual_algebra_checks.json':(1660,'e7546be7d5ab71d67016006ddad14d7784decc3dfa21b2874e9a3ae03eded108'),
 'signed_block_02_certificate.json':(125460,'ec2a9b01a3b2f685f22b46b78ceda177f30da588687b422def78840854b9adae'),
 'radial_head_check.json':(138744,'50a7dcaf12dacb7af95e460072351084947ee9734a309b1b8299a47a523584cb'),
 'transform_checks.json':(2368,'5e416c4b53ba1ab620f1f83f5b8e7b876395c593394a9e4df19b780fc5b4a592'),
 'reduction_checks.json':(2107,'0fb79d7f1edf368c6db2eeb2039adebef5b257e79d6a8f515ce8e1c23b12075c'),
 'exact_output.json':(2325,'d55174a89f6e92fa5d0a5c61e73ce7a905938932568242a70d41a31c1c0c89ea'),
 'decay_output.json':(831,'7d7908e8ed87333e002137654c94ee0df3465247d45cd62070216709a16b3728')}
receipt={'started_at_utc':datetime.now(timezone.utc).isoformat(),'python':sys.executable,'python_version':sys.version,'python_sha256':sha(Path(sys.executable).read_bytes()),'source_pairs':[],'embedded_originals':[],'runs':[]}
for name in ('certify_blocks.py','matched_source.py','quadratic_base.py','algebra_checks.py'):
    a=(actual/name).read_bytes();b=(signed/name).read_bytes()
    assert a.count(b'continuation_016_actual_source')==1
    assert a.replace(b'continuation_016_actual_source',b'continuation_016_signed_transform')==b
    receipt['source_pairs'].append({'name':name,'actual_sha256':sha(a),'signed_sha256':sha(b),'exactly_one_lane_name_replacement':True})
originals={}
for name,(length,digest) in expected.items():
    enclosed=(given/name).read_bytes()
    # Exclude the one blank line framing the code fence. No byte within the payload is changed.
    assert enclosed[length:]==b'\r\n'
    original=enclosed[:length]
    assert sha(original)==digest
    originals[name]=original
    receipt['embedded_originals'].append({'name':name,'bytes':length,'sha256':digest,'fence_suffix_hex':enclosed[length:].hex(),'all_internal_bytes_preserved':True})

jobs=[
 ('actual_m02',actual,['certify_blocks.py','02'],'actual_block_02_certificate.json',tree/'logs/relay001/continuation_016_actual_source/block_02_certificate.json'),
 ('actual_angular',actual,['-c','import json, matched_source; print(json.dumps(matched_source.exact_checks(),indent=2))'],None,None),
 ('actual_algebra',actual,['algebra_checks.py'],'actual_algebra_checks.json',tree/'logs/relay001/continuation_016_actual_source/algebra_checks.json'),
 ('signed_m02',signed,['certify_blocks.py','02'],'signed_block_02_certificate.json',tree/'logs/relay001/continuation_016_signed_transform/block_02_certificate.json'),
 ('signed_radial_head',signed,['radial_head_check.py'],'radial_head_check.json',tree/'logs/relay001/continuation_016_signed_transform/radial_head_check.json'),
 ('signed_transform',signed,['transform_checks.py'],'transform_checks.json',tree/'logs/relay001/continuation_016_signed_transform/transform_checks.json'),
 ('signed_reduction',signed,['reduction_checks.py'],'reduction_checks.json',tree/'logs/relay001/continuation_016_signed_transform/reduction_checks.json'),
 ('root_exact',root,['exact_check.py'],'exact_output.json',None),
 ('root_decay',root,['decay_check.py'],'decay_output.json',None)]

def differences(a,b,p=''):
    if type(a)!=type(b):return [{'path':p,'expected':a,'actual':b}]
    if isinstance(a,dict):
        if set(a)!=set(b):return [{'path':p,'expected_keys':list(a),'actual_keys':list(b)}]
        return sum((differences(a[k],b[k],p+'/'+k) for k in a),[])
    if isinstance(a,list):
        if len(a)!=len(b):return [{'path':p,'expected_length':len(a),'actual_length':len(b)}]
        return sum((differences(x,y,p+'/'+str(i)) for i,(x,y) in enumerate(zip(a,b))),[])
    return [] if a==b else [{'path':p,'expected':a,'actual':b}]

for label,cwd,args,expected_name,dest in jobs:
    cmd=[sys.executable,'-X','utf8','-B']+args
    start=datetime.now(timezone.utc).isoformat()
    p=subprocess.run(cmd,cwd=cwd,capture_output=True)
    for suffix,data in [('stdout',p.stdout),('stderr',p.stderr)]:
        with (rawlogs/(label+'.'+suffix)).open('xb') as f:f.write(data)
    entry={'name':label,'command':cmd,'cwd':str(cwd),'started_at_utc':start,'finished_at_utc':datetime.now(timezone.utc).isoformat(),'exit_code':p.returncode,'stdout_bytes':len(p.stdout),'stderr_bytes':len(p.stderr)}
    receipt['runs'].append(entry)
    assert p.returncode==0,(label,p.stderr)
    data=dest.read_bytes() if dest else p.stdout
    entry.update({'output_bytes':len(data),'output_sha256':sha(data)})
    if expected_name:
        original=originals[expected_name]
        diff=differences(json.loads(original),json.loads(data))
        entry.update({'expected_companion':expected_name,'complete_raw_byte_identical':original==data,'complete_parsed_differences':diff})
        if label=='root_exact':
            assert len(diff)==3 and all(x['path'].startswith('/source_bindings/') and x['path'].endswith('/path') for x in diff)
        else:assert not diff
    else:
        obs=json.loads((given/'ANGULAR_EXACT_OBSERVATION.json').read_bytes())
        assert json.loads(data)==obs['angular']
        assert sha((actual/'matched_source.py').read_bytes())==obs['source_code_sha256']
        assert sha((actual/'quadratic_base.py').read_bytes())==obs['base_code_sha256']
        entry['complete_angular_subobject_and_source_hashes_equal']=True
    print(json.dumps(entry),flush=True)
receipt['finished_at_utc']=datetime.now(timezone.utc).isoformat()
receipt['scope']='Fresh exact arithmetic reproduction; no Decimal main, no infinite theorem or endpoint conclusion inferred from process exit.'
with (run/'EXACT_REPRODUCTION_RECEIPT.json').open('x',encoding='utf-8',newline='\n') as f:json.dump(receipt,f,indent=2)
