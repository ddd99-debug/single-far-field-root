"""Bounded terminal-stage publication; reuses existing credential/API/guard/policy flow.
prepare creates a sibling Git object, not a local branch rewrite. publish is explicit.
"""
from pathlib import Path
import importlib.util, json, subprocess, sys, re, time, urllib.error, http.client, ssl
from c120_contract import approval_guard, whitespace_guard
H=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('prior',H.parents[2]/'.runtime/c064_publication_001/publish_c064.py')
p=importlib.util.module_from_spec(spec); spec.loader.exec_module(p)
p.BASE='841dce2218deab3d83c0e605de682776b49066a4'
mode=sys.argv[1]; p.need(mode in ('prepare','whitespace','publish','finish-publication','confirm-publication','readback','ci'),'Unknown operation')
op=H/('operation_'+mode+'_'+p.now().replace(':','').replace('.',''))
op.mkdir(); p.OP=op
snap=p.load(H/'SNAPSHOT.json'); allow=p.load(H/'ALLOWLIST.json')
PREFIX=allow['prefix']; MARKER='<!-- A01-C120-T -->'
p.need(allow['baseline']==p.BASE and PREFIX==p.PREFIX+'/continuation_120/','Wrong archive scope/baseline')
p.need(bool(allow['files']) and all(row['path'].startswith(PREFIX) for row in allow['files']),'Empty/out-of-scope allowlist')
p.need(p.sha((H/'FINAL_SCOPE_READY.json').read_bytes())==allow['final_scope_ready_sha256'],'Final readiness changed after curation')
approval_guard(p,H,allow['root_approval_pin_sha256'])
def gitin(args,raw=None,index=None):
    e=p.env_git()
    if index: e['GIT_INDEX_FILE']=str(index)
    r=subprocess.run(['git','-c','core.longpaths=true','-c','core.fsmonitor=false',*args],input=raw,cwd=p.REPO,env=e,capture_output=True)
    p.need(r.returncode==0,'Git operation failed: '+str(args[:2])+' '+r.stderr.decode(errors='replace'))
    return r.stdout
def local_guard():
    p.need(p.git('rev-parse','HEAD').decode().strip()==snap['local_head'],'Local HEAD changed')
    p.need(p.git('branch','--show-current').decode().strip()==p.BRANCH,'Local branch changed')
    p.need(p.sha(Path(snap['index_path']).read_bytes())==snap['local_index_sha256'],'Original index changed')
    def relevant(b):
        ignore=(PREFIX,p.PREFIX+'/continuation_120/runtime/publication/')
        return [r for r in b.split(b'\0') if r and not r[3:].decode().startswith(ignore)]
    p.need(relevant(p.git('status','--porcelain=v1','-z'))==relevant((H/'LOCAL_STATUS.z').read_bytes()),'Other working status changed')
    p.need(p.sha((p.REPO/p.POLICY).read_bytes())==p.POLICY_SHA,'Policy modified')
def tree_guard(head):
    p.need(p.git('rev-list','--parents','-n','1',head).decode().split()==[head,p.BASE],'Wrong sole parent')
    rows=p.git('diff','--no-renames','--name-status','-z',p.BASE,head).split(b'\0')[:-1]
    pairs=list(zip(rows[::2],rows[1::2])); expected=[r['path'] for r in allow['files']]
    p.need(all(s==b'A' for s,_ in pairs),'Non-additive change')
    p.need(sorted(n.decode() for _,n in pairs)==sorted(expected) and len(expected)==len(set(expected)),'Diff differs from allowlist')
    for row in allow['files']:
        raw=p.git('show',head+':'+row['path'])
        p.need(len(raw)==row['bytes'] and p.sha(raw)==row['sha256'],'Tree hash mismatch '+row['path'])
        p.need((p.REPO/row['path']).read_bytes()==raw,'Local archive changed')
    exclusions=p.load(p.EXCLUSIONS)
    p.need(p.sha(p.EXCLUSIONS.read_bytes())==p.EXCLUSIONS_SHA,'Old exclusion contract changed')
    committed={x.decode() for x in p.git('ls-tree','-r','--name-only','-z',head).split(b'\0') if x}
    indexed={x.decode() for x in p.git('ls-files','-z').split(b'\0') if x}
    for row in exclusions['files']:
        raw=(p.RELAY/row['path']).read_bytes(); name=p.PREFIX+'/'+row['path']
        p.need(len(raw)==row['bytes'] and p.sha(raw)==row['sha256'],'Frozen private file changed')
        p.need(name not in committed and name not in indexed,'Excluded private original indexed')
    p.need(not any(x.startswith(p.PREFIX+'/continuation_064/') for x in committed),'Unpublished C064 included')
    return {'files':len(expected),'all_exact':True,'additions_only':True,'C064_absent':True,'244_excluded_files_preserved_and_absent':len(exclusions['files'])==244}
def remote_guard(head,state=None):
    pr,_=p.api('pulls/91'); issue,_=p.api('issues/89'); cs=p.comments()
    p.check_pr(pr,head); p.guards_match(snap,pr,issue,cs,state)
    p.need(pr['head']['repo']['private'] is True,'Repo privacy changed')
    p.need(p.git('ls-remote','origin','refs/heads/'+p.BRANCH).decode().split()[0]==head,'Remote ref race')
    return pr,issue,cs
def bodies(head):
    # Explicit complete root-reviewed closeout text; not a mathematical promotion.
    pr_add=(H/'PR_ADDITION_TEMPLATE.md').read_text(encoding='utf-8').replace('{{HEAD}}',head).rstrip()
    comment=(H/'ISSUE_COMMENT_TEMPLATE.md').read_text(encoding='utf-8').replace('{{HEAD}}',head).rstrip()+'\n'
    p.need(pr_add.count(MARKER)==1 and comment.count(MARKER)==1,'Wrong phase marker')
    p.need(pr_add==MARKER+'\nC120: #89; CB/SC UNRESOLVED.','PR change must remain the compact C120 pointer')
    p.need('{{' not in pr_add+comment and '__ROOT_FILL_' not in pr_add+comment,'Unfilled publication payload')
    old_tail='<!-- A01-C119-T -->\nC119: #89; CB/SC UNRESOLVED.'
    original=snap['pr']['body']
    p.need(original.rstrip().endswith(old_tail) and original.count(old_tail)==1,'Unexpected compact PR tail')
    # Replace only the final compact pointer; substantive history and old Issue report remain frozen.
    pr=original[:original.rfind(old_tail)]+pr_add+'\n'
    p.save(op/'PR_POINTER_REPLACEMENT.json',{'old_tail':old_tail,'new_tail':pr_add,'old_body_sha256':p.sha(original.encode()),'new_body_sha256':p.sha(pr.encode()),'old_substantive_prefix_preserved':True})
    p.need(len(pr)<=65536 and len(comment)<=65536,'GitHub text limit exceeded')
    p.need(p.metadata(pr)==p.metadata(snap['pr']['body']),'PR metadata changed')
    title=(H/'PR_TITLE.txt').read_text(encoding='utf-8').strip()
    p.need(0<len(title)<=256,'Invalid title')
    p.need(title==snap['pr']['title'],'Only the final compact PR pointer is authorized by this preparation')
    return {'title':title,'body':pr},comment

local_guard()
if mode=='prepare':
    p.need(not (H/'PREPARED.json').exists(),'Already prepared')
    remote_guard(p.BASE)
    idx=op/'stage120.index'; p.need(not idx.exists(),'Alternate index already exists')
    gitin(['read-tree',p.BASE],index=idx)
    lines=[]
    for row in allow['files']:
        raw=(p.REPO/row['path']).read_bytes(); p.need(p.sha(raw)==row['sha256'],'Allowlist stale')
        oid=gitin(['hash-object','-w','--stdin'],raw).decode().strip()
        lines.append(('100644 '+oid+'\t'+row['path']+'\n').encode())
    gitin(['update-index','--index-info'],b''.join(lines),idx)
    tree=gitin(['write-tree'],index=idx).decode().strip()
    head=gitin(['commit-tree',tree,'-p',p.BASE],b'Archive C120 fixed-plane static matching and scoped prolate obstruction research\n\nSame topology Goal and native lead. Exact mathematical scope and actual review/submission disposition are recorded in RESULT. No general CB/SC or canonical promotion. Preserve C064, the local fork and frozen evidence.\n').decode().strip()
    guard=tree_guard(head); payload,comment=bodies(head)
    p.save(H/'PR_PAYLOAD.json',payload); (H/'PR_BODY.md').write_text(payload['body'],encoding='utf-8',newline='\n')
    (H/'ISSUE_COMMENT.md').write_text(comment,encoding='utf-8',newline='\n')
    args=[sys.executable,'-X','utf8','-B',str(p.REPO/p.POLICY),'--base',snap['pr']['base']['sha'],'--head',head,'--branch',p.BRANCH,'--pr-body-file',str(H/'PR_BODY.md'),'--pr-author','ddd99-debug','--repository-owner','ddd99-debug','--base-repository',p.REPOSITORY,'--head-repository',p.REPOSITORY]
    policy=p.run_command(args,'POLICY',check=False)
    diff=p.run_command(['git','diff','--check',p.BASE,head],'DIFF_CHECK',check=False)
    rec={'head':head,'tree':tree,'parent':p.BASE,'local_head_preserved':snap['local_head'],'tree_guard':guard,'policy_exit':policy.returncode,'diff_exit':diff.returncode,'observed_utc':p.now(),'operation_dir':str(op),'payload_sha256':p.sha(p.encode(payload)),'comment_sha256':p.sha(comment.encode()),'allowlist_sha256':p.sha((H/'ALLOWLIST.json').read_bytes())}
    p.save(H/'PREPARED.json',rec); local_guard(); print(json.dumps(rec,indent=2))
    p.need(policy.returncode==0 and diff.returncode==0,'Validation failed; do not publish')
elif mode=='whitespace':
    p.need(False,'Inspect current C120 diagnostics; no prior-stage whitespace exception is inherited')
elif mode in ('publish','finish-publication'):
    rec=p.load(H/'PREPARED.json'); head=rec['head']
    whitespace_guard(p,H,rec,allow)
    p.need(p.sha((H/'ALLOWLIST.json').read_bytes())==rec['allowlist_sha256'],'Allowlist changed after validation')
    tree_guard(head)
    payload=p.load(H/'PR_PAYLOAD.json'); comment=(H/'ISSUE_COMMENT.md').read_text(encoding='utf-8')
    p.need(p.sha(p.encode(payload))==rec['payload_sha256'] and p.sha(comment.encode())==rec['comment_sha256'],'Publication text changed after validation')
    if mode=='publish':
        p.need(not (H/'PUSH_ATTEMPT.json').exists(),'Push already attempted; inspect/read back first')
        remote_guard(p.BASE)
        p.save(H/'PUSH_ATTEMPT.json',{'head':head,'parent':p.BASE,'started_utc':p.now(),'nonforce':True})
        push=p.run_command(['git','push','origin',head+':refs/heads/'+p.BRANCH],'PUSH',check=False)
        p.need(push.returncode==0,'Push failed; inspect receipt, no automatic retry')
    else:
        p.need(p.load(H/'PUSH_ATTEMPT.json')['head']==head,'No matching prior push attempt')
        p.need(not any((H/name).exists() for name in ('PR_WRITE_ATTEMPT.json','PR_WRITE_RECEIPT.json','COMMENT_WRITE_ATTEMPT.json','COMMENT_WRITE_RECEIPT.json')),'Metadata already attempted; inspect instead; no write retry')
        # Git push succeeded; the immediate PR API response still showed the old head.
        # No push retry. Fresh guards must now confirm the new Git and PR heads.
    remote_guard(head)
    p.need(not any((H/name).exists() for name in ('PR_WRITE_ATTEMPT.json','PR_WRITE_RECEIPT.json','COMMENT_WRITE_ATTEMPT.json','COMMENT_WRITE_RECEIPT.json')),'Metadata already attempted; inspect instead; no write retry')
    p.save(H/'PR_WRITE_ATTEMPT.json',{'head':head,'started_utc':p.now(),'payload_sha256':rec['payload_sha256'],'no_automatic_retry':True})
    p.WRITE=True
    newpr,_=p.api('pulls/91',payload); p.need(newpr['title']==payload['title'] and newpr['body']==payload['body'],'PR returned payload mismatch')
    p.save(H/'PR_WRITE_RECEIPT.json',newpr)
    remote_guard(head,{'pr':newpr})
    p.save(H/'COMMENT_WRITE_ATTEMPT.json',{'head':head,'started_utc':p.now(),'comment_sha256':rec['comment_sha256'],'no_automatic_retry':True})
    newcomment,_=p.api('issues/89/comments',{'body':comment}); p.need(newcomment['body']==comment,'Comment returned payload mismatch')
    p.save(H/'COMMENT_WRITE_RECEIPT.json',newcomment)
    remote_guard(head,{'pr':newpr,'new_comment':newcomment}); local_guard()
    p.save(H/'PUBLISHED.json',{'head':head,'comment_id':newcomment['id'],'comment_url':newcomment['html_url'],'observed_utc':p.now(),'PR_remains_draft_open_unmerged':True,'original_local_state_preserved':True})
    print(json.dumps(p.load(H/'PUBLISHED.json'),indent=2))
elif mode=='confirm-publication':
    # Both writes already returned exact payloads. A subsequent GET of comments
    # was truncated in transit. Read-only confirmation must never repeat writes.
    rec=p.load(H/'PREPARED.json'); head=rec['head']
    p.need(not (H/'PUBLISHED.json').exists(),'Publication already confirmed')
    p.need(p.load(H/'PUSH_ATTEMPT.json')['head']==head,'Wrong push receipt')
    newpr=p.load(H/'PR_WRITE_RECEIPT.json'); newcomment=p.load(H/'COMMENT_WRITE_RECEIPT.json')
    payload=p.load(H/'PR_PAYLOAD.json'); comment=(H/'ISSUE_COMMENT.md').read_text(encoding='utf-8')
    p.need(newpr['title']==payload['title'] and newpr['body']==payload['body'],'PR receipt payload mismatch')
    p.need(newcomment['body']==comment,'Comment receipt payload mismatch')
    p.need(p.sha(p.encode(payload))==rec['payload_sha256'] and p.sha(comment.encode())==rec['comment_sha256'],'Payload hashes changed')
    remote_guard(head,{'pr':newpr,'new_comment':newcomment}); local_guard()
    p.save(H/'PUBLISHED.json',{'head':head,'comment_id':newcomment['id'],'comment_url':newcomment['html_url'],'observed_utc':p.now(),'PR_remains_draft_open_unmerged':True,'original_local_state_preserved':True,'read_only_confirmation_after_truncated_GET':True,'publication_writes_repeated':False})
    print(json.dumps(p.load(H/'PUBLISHED.json'),indent=2))
elif mode=='ci':
    receipt=p.load(H/'REMOTE_READBACK.json'); head=receipt['head']
    p.need(receipt['remote_all_archive_files_byte_equal'] is True,'No full remote byte readback')
    pr,issue,cs=remote_guard(head,{'pr':p.load(H/'PR_WRITE_RECEIPT.json'),'new_comment':p.load(H/'COMMENT_WRITE_RECEIPT.json')})
    ci=p.checks(head); local_guard()
    latest=ci['required_policy_latest']
    rec={'head':head,'observed_utc':p.now(),'required_policy_success':ci['required_policy_success'],'required_policy_latest':latest,'original_remote_readback_sha256':p.sha((H/'REMOTE_READBACK.json').read_bytes()),'remote_all_archive_files_byte_equal_at':receipt['observed_utc'],'PR_still_draft_open_unmerged':True,'Issue_and_old_comments_preserved':True,'local_state_preserved':True}
    p.save(op/'CI.json',rec); p.save(H/'LATEST_CI.json',rec)
    print(json.dumps({'head':head,'observed_utc':rec['observed_utc'],'required_policy_success':ci['required_policy_success'],'checks':[{'id':c['id'],'name':c['name'],'status':c['status'],'conclusion':c['conclusion']} for c in ci['check-runs']]},indent=2))
else:
    rec=p.load(H/'PREPARED.json'); head=rec['head']; pub=p.load(H/'PUBLISHED.json')
    newpr=p.load(H/'PR_WRITE_RECEIPT.json'); newcomment=p.load(H/'COMMENT_WRITE_RECEIPT.json')
    pr,issue,cs=remote_guard(head,{'pr':newpr,'new_comment':newcomment})
    # Prepared commit objects already exist locally. Independent immutable HTTPS
    # reads verify the remote archive without fetch or remote-tracking ref changes.
    guard=tree_guard(head)
    # Independently read all newly archived raw blobs over authenticated HTTPS.
    # Same guards/URLs/hashes; only independent immutable HTTPS reads overlap.
    from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
    from threading import Lock, Event
    remote_files=[]
    read_lock=Lock(); stop_reads=Event()
    def read_one(row):
        p.need(not stop_reads.is_set(),'Readback stopped after a prior failure')
        url='https://api.github.com/repos/'+p.REPOSITORY+'/contents/'+row['path']+'?ref='+head
        req=p.urllib.request.Request(url,headers={'Authorization':'Bearer '+p.CREDENTIAL,'Accept':'application/vnd.github.raw+json','X-GitHub-Api-Version':'2022-11-28'})
        for attempt in range(1,4):
            p.need(not stop_reads.is_set(),'Readback stopped after a prior failure')
            try:
                with p.urllib.request.urlopen(req,timeout=60) as response:
                    raw=response.read(); http_status=response.status
                    request_id=response.headers.get('X-GitHub-Request-Id')
                break
            except (urllib.error.URLError,TimeoutError,ConnectionError,http.client.IncompleteRead,ssl.SSLError) as error:
                failure={'observed_utc':p.now(),'path':row['path'],'attempt':attempt,'exception_type':type(error).__name__,'error':str(error),'read_only':True}
                with read_lock:
                    with (op/'READBACK_TRANSPORT_ERRORS.jsonl').open('a',encoding='utf-8') as stream: stream.write(json.dumps(failure)+'\n')
                # Stop on rate-limit response, rather than increasing/retrying traffic.
                if (isinstance(error,urllib.error.HTTPError) and error.code not in (500,502,503,504)) or attempt==3:
                    stop_reads.set(); raise
                time.sleep(2*attempt)
        p.need(len(raw)==row['bytes'] and p.sha(raw)==row['sha256'],'REMOTE byte mismatch: '+row['path'])
        return {'path':row['path'],'bytes':len(raw),'sha256':p.sha(raw),'matches':True,'immutable_ref':head,'http_status':http_status,'request_id':request_id,'attempts':attempt}
    rows=iter(allow['files'])
    with ThreadPoolExecutor(max_workers=3) as pool:
        active={pool.submit(read_one,row) for row in [next(rows,None) for _ in range(3)] if row is not None}
        try:
            while active:
                done,active=wait(active,return_when=FIRST_COMPLETED)
                for future in done:
                    result=future.result()
                    remote_files.append(result)
                    with (op/'READBACK_PROGRESS.jsonl').open('a',encoding='utf-8') as stream: stream.write(json.dumps(result)+'\n')
                    row=next(rows,None)
                    if row is not None: active.add(pool.submit(read_one,row))
        except BaseException:
            stop_reads.set()
            for future in active: future.cancel()
            raise
    remote_files.sort(key=lambda row:row['path'])
    p.need(len(remote_files)==len(allow['files']),'Incomplete remote readback')
    pr,issue,cs=remote_guard(head,{'pr':newpr,'new_comment':newcomment})
    guard=tree_guard(head)
    ci=p.checks(head); local_guard()
    receipt={'observed_utc':p.now(),'head':head,'remote_branch':p.BRANCH,'private_repository':pr['head']['repo']['private'],
      'required_policy_success':ci['required_policy_success'],'required_policy_latest':ci['required_policy_latest'],
      'remote_all_archive_files_byte_equal':True,'remote_files':remote_files,'tree_guard':guard,
      'PR_payload_exact':True,'Issue_body_and_old_comments_preserved':True,'comment_url':pub['comment_url'],
      'local_head_index_and_other_working_status_preserved':True,'local_remote_divergence_intentional':True,
      'old_new_goal_state':'Supported old/new Goal observations and actual pause receipts are separately preserved; old unchanged, no terminal promotion','stage':'continuation_120','archive':'continuation_120','canonical_unchanged':True,'merged':False}
    p.save(H/'REMOTE_READBACK.json',receipt)
    print(json.dumps({k:v for k,v in receipt.items() if k!='remote_files'},ensure_ascii=False,indent=2))
