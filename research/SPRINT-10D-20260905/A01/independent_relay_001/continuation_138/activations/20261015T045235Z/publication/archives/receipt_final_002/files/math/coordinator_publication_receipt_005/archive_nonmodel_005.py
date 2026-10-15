"""Existing private Git-data archive, with bounded GET transport recovery.

No timeout, credential, permission, service or configuration change. Only GETs
may retry a transient timeout/connection EOF (maximum three attempts). HTTP
permission/rate responses and every write fail closed without automatic retry.
GitHub's documented tree.content field uploads the already-frozen UTF-8 blobs
in one tree request; exact blob hashes and additions are checked before commit.
Reference: https://docs.github.com/en/rest/git/trees#create-a-tree
"""
from pathlib import Path
import runpy,ssl,urllib.error,time,json,sys

loaded=runpy.run_path(str(Path(__file__).resolve().parent/'archive_nonmodel_004.py'),run_name='c138_archive_library')
g=loaded['api'].__globals__
original_api=g['api'];original_channel=g['channel']

def transient(exc):
    if isinstance(exc,urllib.error.HTTPError):return False
    reason=exc.reason if isinstance(exc,urllib.error.URLError) else exc
    return isinstance(reason,(TimeoutError,ConnectionResetError,ConnectionAbortedError,ssl.SSLEOFError)) or (isinstance(reason,ssl.SSLError) and 'UNEXPECTED_EOF_WHILE_READING' in str(reason))

def note(path,attempt,exc):
    if g['OP'] is not None:
        with (g['OP']/'GET_TRANSPORT_RETRIES.jsonl').open('a',encoding='utf-8') as f:
            f.write(json.dumps({'at':g['now'](),'path':path,'failed_attempt':attempt,'next_attempt':attempt+1,'error_type':type(exc).__name__,'read_only':True,'timeout_unchanged':True,'no_permission_or_rate_bypass':True})+'\n')

def channel():
    for attempt in range(1,4):
        try:return original_channel()
        except Exception as exc:
            if attempt==3 or not transient(exc):raise
            note('existing_channel_initial_GET',attempt,exc)
            g['CHANNEL']=None
            time.sleep(1 if attempt==1 else 3)

def api(path,body=None,method=None,missing=False,raw=False):
    effective=method or ('GET' if body is None else 'POST')
    for attempt in range(1,4):
        try:return original_api(path,body,method,missing,raw)
        except Exception as exc:
            if effective!='GET' or attempt==3 or not transient(exc):raise
            note(path,attempt,exc)
            time.sleep(1 if attempt==1 else 3)

g['api']=api;g['channel']=channel
exec('''def publish(dest):
    need(WRITE,'publish requires --write');snap=validate_local(dest);prepared=load(dest/'PREPARED.json')
    need(prepared['snapshot_sha256']==sha((dest/'SNAPSHOT.json').read_bytes()),'Prepared snapshot changed')
    need(not (dest/'WRITE_INTENT.json').exists(),'Existing write attempt: reconcile outcome, no blind retry')
    need(guard()==prepared['guard'],'Guard changed since preparation')
    ref=api('git/ref/heads/'+BRANCH,missing=True)
    need((ref is None and prepared['create_branch']) or (ref and not prepared['create_branch'] and ref['object']['sha']==prepared['parent']),'Publication branch moved')
    trees=Trees();exclusions(trees,prepared['parent_tree'])
    save(dest/'WRITE_INTENT.json',{'at':now(),'parent':prepared['parent'],'snapshot_sha256':prepared['snapshot_sha256'],'no_blind_retry':True,'inline_tree_content':True})
    expected=[];inline=[]
    for row in snap['files']:
        b=(dest/'payload'/row['path']).read_bytes()
        need(blob(b)==row['git_blob_sha1'],'Frozen payload blob mismatch')
        base={'path':row['remote_path'],'mode':'100644','type':'blob'}
        expected.append({**base,'sha':row['git_blob_sha1']})
        inline.append({**base,'content':b.decode('utf-8')})
    body={'base_tree':prepared['parent_tree'],'tree':inline}
    save(dest/'INLINE_TREE_REQUEST_BINDING.json',{'at':now(),'bytes':len(enc(body)),'sha256':sha(enc(body)),'entries':len(inline),'documented_GitHub_tree_content':True,'write_automatic_retries':0})
    tree=api('git/trees',body)
    save(dest/'CREATED_TREE.json',{'at':now(),'sha':tree['sha'],'base_tree':prepared['parent_tree']})
    need(sorted(trees.additions(prepared['parent_tree'],tree['sha']),key=lambda x:x['path'])==sorted(expected,key=lambda x:x['path']),'Tree contains unexpected changes or different blob bytes')
    commit=api('git/commits',{'message':'research: archive Rethlas C138 sphere-interior full-wall '+('stop evidence' if snap['stopped'] else 'increment')+' '+snap['label'],'tree':tree['sha'],'parents':[prepared['parent']]});head=commit['sha']
    need(guard()==prepared['guard'],'Guard changed before branch publication')
    ref=api('git/ref/heads/'+BRANCH,missing=True)
    need((ref is None and prepared['create_branch']) or (ref and not prepared['create_branch'] and ref['object']['sha']==prepared['parent']),'Concurrent branch update detected')
    intent={'head':head,'parent':prepared['parent'],'guard':prepared['guard'],'exclusions_preserved':prepared['exclusions_preserved'],'branch':BRANCH,'tree':tree['sha'],'at':now()}
    save(dest/'CREATED_COMMIT.json',intent)
    if prepared['create_branch']:v=api('git/refs',{'ref':'refs/heads/'+BRANCH,'sha':head})
    else:v=api('git/refs/heads/'+BRANCH,{'sha':head,'force':False},method='PATCH')
    need(v['object']['sha']==head,'Branch response mismatch');save(dest/'PUBLISHED.json',intent)
    return readback(dest)
''',g)
try:g['main']()
except Exception as exc:
    result={'status':'STOPPED_FAIL_CLOSED','error_type':type(exc).__name__,'reason':str(exc),'remote_write_enabled':g['WRITE'],'writes_automatically_retried':False}
    if g['OP']:g['save'](g['OP']/'FAILURE.json',result)
    print(json.dumps(result),file=sys.stderr);sys.exit(1)
