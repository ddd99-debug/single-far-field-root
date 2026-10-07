"""Read-only uploaded ref/PR/issue census into a separate bare mirror. Never fetch original checkout."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,subprocess,importlib.util,re,urllib.request,urllib.error
A=Path(__file__).resolve().parents[1];R=A.parent;REPO=R.parents[3];H=A/'runtime/corpus_inventory';H.mkdir()
M=Path('G:/RH_C107_CORPUS_READONLY_20261004_005329');assert not M.exists();M.mkdir()
spec=importlib.util.spec_from_file_location('existing_private_helper',R/'.runtime/c064_publication_001/publish_c064.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p);p.OP=H/'private_api';p.OP.mkdir()
def now():return datetime.now(timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def save(path,v):path.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
pr,_=p.api('pulls/91');issue,_=p.api('issues/89');cs=p.comments()
head=pr['head']['sha'];p.check_pr(pr,head);assert pr['head']['repo']['private']
save(H/'LIVE_CORE_SNAPSHOT.json',{'observed_utc':now(),'pr':pr,'issue':issue,'comments':cs})
save(H/'LIVE_CORE_RECEIPT.json',{'observed_utc':now(),'remote_head':head,'frozen_C106': 'af9b4e6381283b0eaf5cdd72ce7c33c668d5a909','increment':head!='af9b4e6381283b0eaf5cdd72ce7c33c668d5a909','repository_private':True,'draft_open_unmerged':True,'comments':len(cs),'goal_model_requests':0})
calls=[];count=0
def api(path):
    global count
    count+=1
    assert re.fullmatch(r'(pulls|issues|issues/comments|pulls/comments)\?[^#]+|pulls/[0-9]+/reviews\?[^#]+',path),path
    u='https://api.github.com/repos/'+p.REPOSITORY+'/'+path
    req=urllib.request.Request(u,headers={'Authorization':'Bearer '+p.CREDENTIAL,'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28'},method='GET')
    start=now()
    try:
        with urllib.request.urlopen(req,timeout=60) as res:raw=res.read();status=res.status;remain=res.headers.get('X-RateLimit-Remaining')
        out=json.loads(raw);save(H/('api_%04d.private.json'%count),out)
        calls.append({'start':start,'end':now(),'path':path,'status':status,'bytes':len(raw),'sha256':sha(raw),'remaining':remain})
        return out
    except Exception as e:
        calls.append({'start':start,'end':now(),'path':path,'error_type':type(e).__name__,'not_retried':True})
        save(H/'API_READ_FAILURE.json',{'calls':calls})
        raise
def pages(endpoint):
    out=[]
    for page in range(1,1001):
        sep='&' if '?'in endpoint else '?'
        batch=api(endpoint+sep+'per_page=100&page='+str(page));out.extend(batch)
        if len(batch)<100:return out
    raise RuntimeError('Pagination did not terminate.')
prs=pages('pulls?state=all');issues=pages('issues?state=all')
ics=pages('issues/comments');pcs=pages('pulls/comments')
reviews=[]
for row in prs:reviews.extend(pages('pulls/'+str(row['number'])+'/reviews'))
save(H/'API_CENSUS_RECEIPT.json',{'observed_utc':now(),'calls':calls,'pulls':len(prs),'issues_including_pulls':len(issues),'issue_comments':len(ics),'review_comments':len(pcs),'reviews':len(reviews),'get_only':True,'raw_local_only':True})
mentions={}
for kind,rows in [('issue',issues),('issue_comment',ics),('pr',prs),('pr_review_comment',pcs),('pr_review',reviews)]:
    for row in rows:
        for s in set(re.findall(r'(?<![0-9a-f])[0-9a-f]{40}(?![0-9a-f])',row.get('body') or '',re.I)):
            mentions.setdefault(s.lower(),[]).append({'kind':kind,'url':row.get('html_url') or row.get('url'),'number':row.get('number'),'id':row.get('id')})
heads=[{'number':x['number'],'state':x['state'],'merged':x.get('merged_at') is not None,'head_sha':x['head']['sha'],'head_ref':x['head']['ref'],'head_repo':(x['head'].get('repo') or {}).get('full_name'),'url':x['html_url']} for x in prs]
save(H/'PR_HEADS.json',heads);save(H/'MENTIONED_SHA_REFERENCES.json',mentions)
url='https://github.com/'+p.REPOSITORY+'.git'
env=p.env_git()
def cmd(args,label,cwd=M):
    r=subprocess.run(args,cwd=cwd,env=env,capture_output=True)
    (H/(label+'.stdout.txt')).write_bytes(p.clean_auth(r.stdout));(H/(label+'.stderr.txt')).write_bytes(p.clean_auth(r.stderr))
    save(H/(label+'.json'),{'argv':args,'cwd':str(cwd),'exit_code':r.returncode,'finished_utc':now(),'original_checkout_not_used':True})
    if r.returncode:raise RuntimeError(label+' failed; no force/retry')
    return r.stdout
remote=cmd(['git','ls-remote',url],'ls_remote_before')
refs=[{'oid':line.split()[0],'ref':line.split()[1]} for line in remote.decode().splitlines()]
save(H/'REMOTE_REFS.json',{'observed_utc':now(),'refs':refs})
cmd(['git','clone','--mirror',url,str(M/'repo.git')],'mirror_clone')
bare=M/'repo.git'
def bg(*args,check=True):
    r=subprocess.run(['git','-c','core.longpaths=true','--git-dir='+str(bare),*args],env=env,capture_output=True)
    if check and r.returncode:raise RuntimeError('bare git failed: '+args[0])
    return r
available={x.decode().split()[0] for x in bg('rev-list','--all').stdout.splitlines()}
extra=[];failures=[]
targets={x['head_sha']:'pr_head' for x in heads}
targets.update({s:'mentioned_body_sha' for s in mentions})
targets.update({s:'frozen_baseline' for s in ['af9b4e6381283b0eaf5cdd72ce7c33c668d5a909','277867aac075f0a6a9f4a4e3110963e00f26f08a']})
for s,kind in targets.items():
    typ=bg('cat-file','-t',s,check=False)
    if typ.returncode==0 and typ.stdout.strip()==b'commit':
        bg('update-ref','refs/corpus/'+kind+'/'+s,s);extra.append({'sha':s,'kind':kind,'status':'ALREADY_READABLE_COMMIT'})
        continue
    if typ.returncode==0:
        failures.append({'sha':s,'kind':kind,'status':'READABLE_NONCOMMIT','type':typ.stdout.decode().strip()});continue
    r=bg('fetch','--no-tags','origin',s+':refs/corpus/'+kind+'/'+s,check=False)
    if r.returncode==0:
        extra.append({'sha':s,'kind':kind,'status':'FETCHED_EXPLICIT_COMMIT'})
    else:
        failures.append({'sha':s,'kind':kind,'status':'NOT_READABLE_BY_EXPLICIT_FETCH','stderr_sha256':sha(r.stderr)})
        (H/('fetch_'+s+'.stderr.txt')).write_bytes(p.clean_auth(r.stderr))
    if (len(extra)+len(failures))%20==0:print(json.dumps({'progress':'EXPLICIT_SHA_READS','checked':len(extra)+len(failures),'targets':len(targets)}),flush=True)
finalrefs=bg('for-each-ref','--format=%(refname) %(objectname)').stdout
(H/'MIRROR_REFS.txt').write_bytes(finalrefs)
remote2=cmd(['git','ls-remote',url],'ls_remote_after')
save(H/'REF_STABILITY.json',{'observed_utc':now(),'unchanged_remote_advertisement':remote2==remote,'no_original_fetch':True})
save(H/'EXPLICIT_COMMIT_READS.json',{'available':extra,'not_readable_or_noncommit':failures})
scope={'observed_utc':now(),'mirror_path':str(bare),'frozen_C106':'af9b4e6381283b0eaf5cdd72ce7c33c668d5a909','pre_C106':'277867aac075f0a6a9f4a4e3110963e00f26f08a','remote_head_observed':head,'remote_ref_count':len(refs),'mirror_ref_count':len(finalrefs.splitlines()),'PR_heads_open_closed':heads,'mentioned_commit_reference_count':len(mentions),'explicit_commit_reads':len(extra),'inaccessible_or_noncommit':failures,'reachable_commits':len(bg('rev-list','--all').stdout.splitlines()),'coverage_definition':'All currently readable advertised refs, open/closed PR heads and explicit Issue/PR body SHAs with their reachable history. Not proof-by-proof auditing.','gaps':['Deleted uploaded objects with no currently readable reference cannot be guaranteed.','Unuploaded local objects including C064 excluded.','Private model transcripts/live memory not proof evidence.'],'original_HEAD':p.git('rev-parse','HEAD').decode().strip(),'original_index_sha256':sha((REPO/'.git/index').read_bytes()),'original_fetch_reset_checkout_clean':False,'credentials_exported':False}
save(A/'CORPUS_SCOPE.json',scope)
print(json.dumps({k:scope[k] for k in ['observed_utc','mirror_path','remote_head_observed','remote_ref_count','mirror_ref_count','mentioned_commit_reference_count','explicit_commit_reads','reachable_commits']}),flush=True)

