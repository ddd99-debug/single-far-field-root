"""C113 exact boundaries. File hashing is not a mathematical verdict."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, subprocess
A=Path(__file__).resolve().parents[1]; G=A.parent/'continuation_097/native/generation'; P=G/'results/c018_topology/T018'
sha=lambda b:hashlib.sha256(b).hexdigest()
load=lambda p:json.loads(p.read_bytes())
def audit(rows,base=None,key='path'):
    result=[]
    for r in rows:
        f=base/r[key] if base else Path(r[key]); b=f.read_bytes()
        assert len(b)==r['bytes'] and sha(b)==r['sha256'],str(f)
        result.append({'path':r[key],'bytes':len(b),'sha256':sha(b)})
    return {'files':len(result),'all_unchanged':True,'records':result}
old=audit(load(A/'runtime/OLD_NATIVE_BOUNDARY_HASHES.json')['files'],G)
configs=audit(load(A/'runtime/UNCHANGED_NATIVE_CONFIG_SOURCES.json'))
inputs=audit(load(A/'INPUT_MANIFEST.json')['entries'],G,'staged_path')
ready=load(P/'FINAL_READY.json')
sealed=[]
for line in (P/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    digest,name=line.split('  ',1); f=P/name
    assert f.resolve().is_relative_to(P.resolve())
    b=f.read_bytes(); assert sha(b)==digest,name
    sealed.append({'path':name,'bytes':len(b),'sha256':digest})
integrity=load(P/'INTEGRITY_REPORT.json')
assert integrity['checksum_sha256']==sha((P/'CHECKSUMS.sha256').read_bytes())
assert integrity['checksummed_files']==len(sealed)
assert integrity['owned_pending']==0 and integrity['owned_authors_returned_closed']==3 and integrity['owned_reviewers_returned_closed']==2
packets={}
for name in ('review_packet001','review_packet002'):
    home=P/name; binding=load(home/'BINDING.json')
    packets[name]={'binding_sha256':sha((home/'BINDING.json').read_bytes()),'payload':audit(binding['files'],home)}
for r in load(P/'review_packet001/SOURCE_EXTRACTION_BINDINGS.json'):
    f=G/r['source'] if r['source'].startswith('inputs/') else P/r['source']
    assert sha(f.read_bytes())==r['sha256'],r['source']
first_expected={'R1':'ef426ac74d29dc14ca0344c675cc5a3f7bb45107502cc46f2ccd076200609c62','R2':'584887cf6f1f41434b80c595e9e68e0f0cf19d3478ad1f7ec62db3219d67a34c'}
reviews={}
for role,expected in first_expected.items():
    home=P/'reviews'/role; first=home/'FIRST_REPORT.md'; add=home/'PACKET002_ADDENDUM.md'
    assert sha(first.read_bytes())==expected,role
    assert add.is_file(),role
    text=add.read_text(encoding='utf-8')
    for digest in ('36e541230cd16ff8ebabe52f09c188185770813cf622110c8416e0bb456b875a','e39e12d56cee114194210c4c3075fed36a42e64b9a622cf8046340f2d8b9db97','5baafc4348c9bd9bf4d42cca9587d0e08d54fb668e9a435ead71e03c868318b1'):
        assert digest in text,role+' missing binding'
    close=load(P/'execution001'/('REVIEW_'+role+'_CLOSE_ACTUAL.json'))
    assert 'completed' in close['actual_return']['previous_status'],role
    reviews[role]={'first_report_sha256':expected,'packet002_addendum_sha256':sha(add.read_bytes()),'close_actual':close,'first_report_preserved':True}
for role in ('A','B','C'):
    close=load(P/'execution001'/('AUTHOR_'+role+'_CLOSE_ACTUAL.json'))
    assert 'completed' in close['actual_return']['previous_status'],role
initial=load(A/'runtime/T0_INPUT_RECEIPT.json')
repo=A.parent.parents[3]
def git(*args):
    p=subprocess.run(['git','-c','core.fsmonitor=false',*args],cwd=repo,capture_output=True,check=True)
    return p.stdout.decode().strip()
assert git('rev-parse','HEAD')==initial['local_head']
assert git('branch','--show-current')==initial['branch']
index=Path(git('rev-parse','--path-format=absolute','--git-path','index'))
assert sha(index.read_bytes())==initial['index_sha256']
assert sha((A/'USER_TASK.md').read_bytes())==initial['task_sha256']
assert (A/'USER_TASK.md').read_bytes()==Path('C:/Users/dell/Downloads/C113_JOINT_ZERO_CONTROL_TUBE_CERTIFICATION_TASK.md').read_bytes()
v={'schema':'c113-root-file-boundary-check-v1','observed_utc':datetime.now(timezone.utc).isoformat(),
'old_native_material':{k:old[k] for k in ('files','all_unchanged')},'configuration_hashes_only':{k:configs[k] for k in ('files','all_unchanged')},'input_bindings':{k:inputs[k] for k in ('files','all_unchanged')},
'stage_seal':{'entries':len(sealed),'all_unchanged':True,'checksum_sha256':sha((P/'CHECKSUMS.sha256').read_bytes()),'ready_sha256':sha((P/'FINAL_READY.json').read_bytes()),'integrity_sha256':sha((P/'INTEGRITY_REPORT.json').read_bytes())},
'packet_bindings':packets,'review_bindings':reviews,'local_head_index_branch_preserved':True,'exact_user_input_bytes':True,'semantic_reading_scope':'ROOT_READ_SCOPE.md','new_model_requests':0,'canonical_write':False}
out=A/'runtime/FINAL_BOUNDARY_CHECK.json'; assert not out.exists()
out.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'old_native':old['files'],'configs':configs['files'],'inputs':inputs['files'],'sealed':len(sealed),'packets':2,'closed_roles':5,'all_byte_guards':True}))
