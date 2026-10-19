from publication import *
import base64
tag=sys.argv[1]
assert tag.replace('_','').isalnum()
receipt=json.loads((D/f'{tag}_REMOTE_READBACK.json').read_text(encoding='utf-8'))
ref=receipt['commit'];rows=[]
for x in receipt['files']:
    if x['byte_equal']:
        rows.append({**x,'method':'raw contents API'});continue
    path=x['path'];assert path.startswith(PREFIX)
    line=git('ls-tree',ref,'--',path).decode().strip()
    meta,name=line.split('\t',1);blob=meta.split()[2];assert name==path
    args=['wsl','-e','gh','api','repos/ddd99-debug/single-far-field-root/git/blobs/'+blob]
    run=subprocess.run(args,capture_output=True,timeout=55)
    raw=D/f'{tag}_BLOB_{blob}_ACTUAL_RETURN.json'
    assert not raw.exists()
    raw.write_bytes(run.stdout)
    assert run.returncode==0,run.stderr.decode(errors='replace')
    obj=json.loads(run.stdout);assert obj['encoding']=='base64' and obj['sha']==blob
    received=base64.b64decode(obj['content']);expected=git('show',ref+':'+path)
    rows.append({'path':path,'method':'GitHub git blob base64; blob identity from exact commit tree','git_blob':blob,'actual_return':raw.name,'expected_bytes':len(expected),'received_bytes':len(received),'expected_sha256':hashlib.sha256(expected).hexdigest(),'remote_sha256':hashlib.sha256(received).hexdigest(),'byte_equal':received==expected,'prior_raw_receipt_preserved':True})
target=D/f'{tag}_REMOTE_READBACK_BLOB_RECONCILIATION.json';assert not target.exists()
put(target,{'at_utc':now(),'commit':ref,'prior_raw_receipt':f'{tag}_REMOTE_READBACK.json','file_count':len(rows),'all_equal':all(x['byte_equal'] for x in rows),'files':rows,'no_commit_or_proof_bytes_changed':True})
assert all(x['byte_equal'] for x in rows)
print(json.dumps({'commit':ref,'files':len(rows),'all_equal':True,'blob_reconciled':[x for x in rows if x['method'].startswith('GitHub')]}))
