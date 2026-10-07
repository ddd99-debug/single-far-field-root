"""Prepare the already-existing publisher for literal PR91 preservation.

No remote write, Git mutation, model/service request or shared configuration
change occurs here. The previous prepared source stays byte-for-byte intact.
"""
from pathlib import Path
import ast, hashlib, json

H = Path(__file__).resolve().parent
source = H / 'publish_stage.py'
target = H / 'publish_private_ref.py'
assert not target.exists()
original = source.read_bytes()
s = original.decode('utf-8').replace('\r\n', '\n')
s = s.replace("mode=sys.argv[1];", "ARCHIVE_REF='archive/a01-c122-bridge-01-20261007'\n\nmode=sys.argv[1];", 1)
begin = s.index('def remote_guard(head,state=None):')
end = s.index('\nlocal_guard()\n', begin)
replacement = '''def remote_guard(head,state=None):
    pr,_=p.api('pulls/91'); issue,_=p.api('issues/89'); cs=p.comments()
    p.check_pr(pr,p.BASE); p.guards_match(snap,pr,issue,cs,state)
    p.need(pr['head']['repo']['private'] is True,'Repo privacy changed')
    p.need(p.git('ls-remote','origin','refs/heads/'+p.BRANCH).decode().split()[0]==p.BASE,'Original author ref changed')
    observed=p.git('ls-remote','origin','refs/heads/'+ARCHIVE_REF).decode().split()
    if head==p.BASE:
        p.need(not observed,'Private archive ref already exists; inspect before publishing')
    else:
        p.need(bool(observed) and observed[0]==head,'Private archive ref mismatch')
    return pr,issue,cs

def bodies(head):
    comment=(H/'ISSUE_COMMENT_TEMPLATE.md').read_text(encoding='utf-8').replace('{{HEAD}}',head).rstrip()+'\\n'
    p.need(comment.count(MARKER)==1 and '{{' not in comment and '__ROOT_FILL_' not in comment,'Unfilled or wrong Issue pointer')
    p.need(len(comment)<=65536,'GitHub text limit exceeded')
    payload={'title':snap['pr']['title'],'body':snap['pr']['body']}
    p.need(p.metadata(payload['body'])==p.metadata(snap['pr']['body']),'PR metadata changed')
    p.save(op/'NO_PR_WRITE_PLANNED.json',{'archive_ref':ARCHIVE_REF,'original_author_ref':p.BRANCH,'original_author_head':p.BASE,'original_PR_title_body_state_preserved':True,'PR_payload_used_for_unchanged_local_policy_only':True})
    return payload,comment

'''
s = s[:begin] + replacement + s[end:]
begin = s.index("elif mode in ('publish','finish-publication'):")
end = s.index("elif mode=='confirm-publication':", begin)
publish = '''elif mode in ('publish','finish-publication'):
    rec=p.load(H/'PREPARED.json'); head=rec['head']
    whitespace_guard(p,H,rec,allow)
    p.need(p.sha((H/'ALLOWLIST.json').read_bytes())==rec['allowlist_sha256'],'Allowlist changed after validation')
    tree_guard(head)
    payload=p.load(H/'PR_PAYLOAD.json'); comment=(H/'ISSUE_COMMENT.md').read_text(encoding='utf-8')
    p.need(payload=={'title':snap['pr']['title'],'body':snap['pr']['body']},'Original PR policy input changed')
    p.need(p.sha(p.encode(payload))==rec['payload_sha256'] and p.sha(comment.encode())==rec['comment_sha256'],'Publication text changed')
    if mode=='publish':
        p.need(not (H/'PUSH_ATTEMPT.json').exists(),'Push already attempted; inspect/read back first')
        remote_guard(p.BASE)
        p.save(H/'PUSH_ATTEMPT.json',{'head':head,'parent':p.BASE,'archive_ref':ARCHIVE_REF,'started_utc':p.now(),'nonforce':True,'original_author_ref_untouched':True})
        push=p.run_command(['git','push','origin',head+':refs/heads/'+ARCHIVE_REF],'PUSH',check=False)
        p.need(push.returncode==0,'Push failed; inspect receipt, no automatic retry')
    else:
        p.need(p.load(H/'PUSH_ATTEMPT.json')['head']==head,'No matching previous archive push')
        p.need(not any((H/n).exists() for n in ('COMMENT_WRITE_ATTEMPT.json','COMMENT_WRITE_RECEIPT.json')),'Comment already attempted; no write retry')
    remote_guard(head)
    p.need(not any((H/n).exists() for n in ('PR_WRITE_ATTEMPT.json','PR_WRITE_RECEIPT.json','COMMENT_WRITE_ATTEMPT.json','COMMENT_WRITE_RECEIPT.json')),'Unexpected prior write; inspect')
    p.save(H/'COMMENT_WRITE_ATTEMPT.json',{'head':head,'started_utc':p.now(),'comment_sha256':rec['comment_sha256'],'no_automatic_retry':True,'PR_write':False})
    p.WRITE=True
    newcomment,_=p.api('issues/89/comments',{'body':comment})
    p.need(newcomment['body']==comment,'Comment returned payload mismatch')
    p.save(H/'COMMENT_WRITE_RECEIPT.json',newcomment)
    remote_guard(head,{'new_comment':newcomment}); local_guard()
    p.save(H/'PUBLISHED.json',{'head':head,'archive_ref':ARCHIVE_REF,'comment_id':newcomment['id'],'comment_url':newcomment['html_url'],'observed_utc':p.now(),'PR91_head_title_body_state_unchanged':True,'original_author_ref_unchanged':True,'original_local_state_preserved':True})
    print(json.dumps(p.load(H/'PUBLISHED.json'),indent=2))

'''
s = s[:begin] + publish + s[end:]
begin = s.index("elif mode=='confirm-publication':")
end = s.index("elif mode=='ci':", begin)
confirm = '''elif mode=='confirm-publication':
    rec=p.load(H/'PREPARED.json'); head=rec['head']
    p.need(not (H/'PUBLISHED.json').exists(),'Publication already confirmed')
    p.need(p.load(H/'PUSH_ATTEMPT.json')['head']==head,'Wrong push receipt')
    newcomment=p.load(H/'COMMENT_WRITE_RECEIPT.json')
    comment=(H/'ISSUE_COMMENT.md').read_text(encoding='utf-8')
    p.need(newcomment['body']==comment and p.sha(comment.encode())==rec['comment_sha256'],'Comment receipt mismatch')
    remote_guard(head,{'new_comment':newcomment}); local_guard()
    p.save(H/'PUBLISHED.json',{'head':head,'archive_ref':ARCHIVE_REF,'comment_id':newcomment['id'],'comment_url':newcomment['html_url'],'observed_utc':p.now(),'PR91_head_title_body_state_unchanged':True,'original_author_ref_unchanged':True,'original_local_state_preserved':True,'read_only_confirmation':True,'publication_writes_repeated':False})
    print(json.dumps(p.load(H/'PUBLISHED.json'),indent=2))

'''
s = s[:begin] + confirm + s[end:]
s = s.replace("p.load(H/'PR_WRITE_RECEIPT.json')", "snap['pr']")
s = s.replace("'remote_branch':p.BRANCH", "'remote_branch':ARCHIVE_REF")
s = s.replace("'PR_payload_exact':True", "'PR91_head_title_body_state_unchanged':True,'original_author_ref_unchanged':True")
assert "p.api('pulls/91',payload)" not in s
assert "head+':refs/heads/'+p.BRANCH" not in s
assert "['git','push','origin',head+':refs/heads/'+ARCHIVE_REF]" in s
assert "args=[sys.executable,'-X','utf8','-B',str(p.REPO/p.POLICY)" in s
ast.parse(s)
target.write_text(s, encoding='utf-8', newline='\n')
assert source.read_bytes() == original
record = {
    'source':source.name, 'source_sha256':hashlib.sha256(original).hexdigest(),
    'target':target.name, 'target_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),
    'archive_ref':'archive/a01-c122-bridge-01-20261007',
    'reason':'Latest visible instruction PR91 untouched; separate private archival ref.',
    'old_source_bytes_preserved':True, 'shared_credentials_API_tree_privacy_policy_and_whitespace_guards_reused':True,
    'repository_policy_modified':False, 'local_HEAD_index_author_branch_changes':False,
    'PR_write_calls':0, 'archive_Git_or_remote_mutations_at_adaptation':0,
    'actual_publication_not_started':True
}
(H/'PRIVATE_REF_ADAPTATION.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(record,indent=2))
