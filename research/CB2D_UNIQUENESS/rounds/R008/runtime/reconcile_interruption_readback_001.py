from publication import *
import base64
receipt=json.loads((D/'INTERRUPTION_CHECKPOINT_001_REMOTE_READBACK.json').read_text(encoding='utf-8'));ref=receipt['commit'];rows=[]
for x in receipt['files']:
 if x['byte_equal']:
  rows.append({**x,'method':'raw contents API'});continue
 path=x['path'];line=git('ls-tree',ref,'--',path).decode().strip();meta,name=line.split('\t',1);blob=meta.split()[2];assert name==path
 run=subprocess.run(['wsl','-e','gh','api','repos/ddd99-debug/single-far-field-root/git/blobs/'+blob],capture_output=True,timeout=55)
 assert run.returncode==0,run.stderr.decode(errors='replace')
 obj=json.loads(run.stdout);assert obj['encoding']=='base64' and obj['sha']==blob
 received=base64.b64decode(obj['content']);expected=git('show',ref+':'+path)
 equal=received==expected
 rows.append({'path':path,'method':'GitHub git blob base64; blob identity from exact commit tree','git_blob':blob,'expected_bytes':len(expected),'received_bytes':len(received),'expected_sha256':hashlib.sha256(expected).hexdigest(),'remote_sha256':hashlib.sha256(received).hexdigest(),'byte_equal':equal,'prior_raw_receipt_preserved':True})
target=D/'INTERRUPTION_CHECKPOINT_001_REMOTE_READBACK_BLOB_RECONCILIATION.json';assert not target.exists()
put(target,{'at_utc':now(),'commit':ref,'prior_raw_receipt':'INTERRUPTION_CHECKPOINT_001_REMOTE_READBACK.json','file_count':len(rows),'all_equal':all(x['byte_equal'] for x in rows),'files':rows,'no_commit_or_proof_bytes_changed':True})
assert all(x['byte_equal'] for x in rows)
print(json.dumps({'commit':ref,'files':len(rows),'all_equal':True,'blob_reconciled':[x for x in rows if x['method'].startswith('GitHub')]}))
