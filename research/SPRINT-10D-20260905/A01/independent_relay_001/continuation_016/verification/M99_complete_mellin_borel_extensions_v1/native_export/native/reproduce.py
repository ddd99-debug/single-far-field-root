from pathlib import Path
import json, hashlib, subprocess, sys, datetime

root=Path(__file__).resolve().parent
restored=root/'restored'
out=root/'reproduction'
out.mkdir(exist_ok=False)
rows=json.loads((restored/'RESTORATION_RECEIPT.json').read_text())['restored_files']
byid={r['id']:r for r in rows}
ids=['NATIVE_CODE_certify_blocks','NATIVE_CODE_quadratic_base','NATIVE_CODE_transform_checks','NATIVE_CODE_reduction_checks','NATIVE_CODE_new_exact_tests','NATIVE_CODE_new_exact_tests_v2','MELLIN_CODE','INTERFACE_CODE']
for id in ids:
    row=byid[id];raw=(restored/row['path']).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==row['sha256']
    dest=out/row['path'];dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_bytes(raw)
gen=out/'generation'
(gen/'logs/relay001/continuation_016_mixed_lower').mkdir(parents=True)
tasks=[('NATIVE_CODE_certify_blocks',['02'],'NATIVE_REPORT_block_02_certificate',0),('NATIVE_CODE_transform_checks',[],'NATIVE_REPORT_transform_checks',0),('NATIVE_CODE_reduction_checks',[],'NATIVE_REPORT_reduction_checks',0),('NATIVE_CODE_new_exact_tests',[],None,1),('NATIVE_CODE_new_exact_tests_v2',[],'NATIVE_REPORT_new_exact_tests',0),('MELLIN_CODE',[],'MELLIN_EXACT_OUTPUT',0),('INTERFACE_CODE',[],'INTERFACE_EXACT_OUTPUT',0)]
def differences(a,b,path=''):
    if type(a)!=type(b):return [{'path':path,'original':a,'replayed':b}]
    if isinstance(a,dict):
        if a.keys()!=b.keys():return [{'path':path,'original_keys':list(a),'replayed_keys':list(b)}]
        return [d for k in a for d in differences(a[k],b[k],path+'/'+str(k))]
    if isinstance(a,list):
        if len(a)!=len(b):return [{'path':path,'original_length':len(a),'replayed_length':len(b)}]
        return [d for i,(x,y) in enumerate(zip(a,b)) for d in differences(x,y,path+'/'+str(i))]
    return [] if a==b else [{'path':path,'original':a,'replayed':b}]
receipt=[]
for id,args,rid,expected in tasks:
    script=out/byid[id]['path']
    cmd=[sys.executable,'-Xutf8','-B',str(script)]+args
    start=datetime.datetime.now(datetime.timezone.utc).isoformat()
    with (out/(id+'.stdout.log')).open('wb') as so,(out/(id+'.stderr.log')).open('wb') as se:
        proc=subprocess.run(cmd,cwd=gen if id.startswith('NATIVE') else script.parent,stdout=so,stderr=se)
    item={'id':id,'command':cmd,'started_utc':start,'exit_code':proc.returncode,'expected_exit':expected,'source_sha256':hashlib.sha256(script.read_bytes()).hexdigest()}
    if rid and proc.returncode==0:
        original=(restored/byid[rid]['path']).read_bytes();current=(out/byid[rid]['path']).read_bytes()
        item.update({'report_id':rid,'raw_original_sha256':hashlib.sha256(original).hexdigest(),'raw_replayed_sha256':hashlib.sha256(current).hexdigest(),'all_value_differences':differences(json.loads(original),json.loads(current))})
        item['all_mathematical_values_equal']=all(x['path'] in ('/timestamp_utc','/at_utc','/python') for x in item['all_value_differences'])
    receipt.append(item)
    (out/'REPRODUCTION_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'id':id,'exit':proc.returncode,'differences':item.get('all_value_differences'),'math_equal':item.get('all_mathematical_values_equal')},ensure_ascii=False),flush=True)
    assert proc.returncode==expected
