from publication_support import *
tag=sys.argv[1]
old=json.loads((D/f'{tag}_REMOTE_READBACK.json').read_text(encoding='utf-8'))
failed=[e['path'] for e in old['files'] if not e['byte_equal']]
assert failed
ref=old['commit'];items=[]
for path in failed:
 expected=git('show',ref+':'+path)
 args=['wsl','-e','gh','api','-H','Accept: application/vnd.github.raw+json','repos/ddd99-debug/single-far-field-root/contents/'+path+'?ref='+ref]
 response=subprocess.run(args,capture_output=True,timeout=55)
 e={'path':path,'code':response.returncode,'expected_bytes':len(expected),'received_bytes':len(response.stdout),'expected_sha256':hashlib.sha256(expected).hexdigest(),'remote_sha256':hashlib.sha256(response.stdout).hexdigest(),'byte_equal':response.returncode==0 and response.stdout==expected,'stderr':response.stderr.decode(errors='replace')}
 if response.returncode:e['failed_stdout_diagnostic']=response.stdout.decode('utf-8',errors='replace')
 items.append(e)
 put(D/f'{tag}_REMOTE_READBACK_RETRY_01.json',{'at_utc':now(),'commit':ref,'mode':'Sequential retry only of failed WSL/API reads. Original failed receipt preserved.','files':items,'all_retried_equal':all(x['byte_equal'] for x in items),'complete':len(items)==len(failed)})
 print(json.dumps({'done':len(items),'total':len(failed),'equal':e['byte_equal']}),flush=True)
assert all(e['byte_equal'] for e in items)
evidence=[{'path':e['path'],'code':e['code'],'stderr':e['stderr']} for e in old['files'] if not e['byte_equal']]
classification='Observed HTTP failure in saved stderr; upstream cause UNKNOWN.' if any('HTTP ' in e['stderr'] for e in evidence) else 'UNKNOWN; nonzero local invocation without a saved diagnostic identifying its cause. Not evidence of remote byte corruption.'
put(D/f'{tag}_REMOTE_READBACK_RECONCILED.json',{'at_utc':now(),'commit':ref,'first_receipt':tag+'_REMOTE_READBACK.json','retry_receipt':tag+'_REMOTE_READBACK_RETRY_01.json','total_files':len(old['files']),'first_pass_equal':len(old['files'])-len(failed),'retry_equal':len(items),'all_equal':True,'initial_failure_evidence':evidence,'initial_failure_classification':classification})
