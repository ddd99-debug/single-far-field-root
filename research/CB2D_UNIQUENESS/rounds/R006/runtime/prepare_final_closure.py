"""Publish archival receipts only after the R006 exact-SHA raw readback succeeds."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,re,subprocess,sys
R=Path(__file__).resolve().parent
ROUND=R.parent
REPO=R.parents[4]
PREFIX='research/CB2D_UNIQUENESS/rounds/R006/'
BRANCH='root/cb2d-r006-20261017'
def now():return datetime.now(timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def js(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def writej(p,o):
    assert not p.exists(),str(p)
    p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def git(*args):return subprocess.check_output(['git',*args],cwd=REPO)
def run(argv):
    start=now();p=subprocess.run(argv,cwd=REPO,capture_output=True)
    return {'started_at_utc':start,'finished_at_utc':now(),'argv':argv,'returncode':p.returncode,'stdout':p.stdout.decode('utf-8',errors='replace'),'stderr':p.stderr.decode('utf-8',errors='replace')}

pub=js(R/'RESEARCH_PUBLICATION.json')
research=pub['research_commit']
rb=js(ROUND/'delivery/REMOTE_READBACK.json')
assert rb['commit']==research and rb['all_byte_equal'] and len(rb['files'])==188
goal=js(R/'FINAL_GOAL_OBSERVATION.json')['goal']
assert goal['threadId']=='01a142a2-c65a-7932-8fcb-cc05c5f7674b' and goal['status']=='paused'
assert git('rev-parse','HEAD').decode().strip()==research
assert git('branch','--show-current').decode().strip()==BRANCH
assert not git('diff','--cached','--name-only').strip()
assert not git('diff','--name-only').strip(), 'Do not alter already frozen tracked files.'
checks=[]
for source_name,dest_name,old_out,new_out in [
    ('audit_isolation.py','verify_final_isolation.py','ISOLATION_AUDIT.json','FINAL_ISOLATION_AUDIT.json'),
    ('inspect_stop_state.py','verify_final_stop.py','STOP_EVIDENCE.json','FINAL_STOP_EVIDENCE.json')]:
    source=R/source_name;dest=R/dest_name
    body=source.read_text(encoding='utf-8').replace(old_out,new_out)
    if dest.exists():
        assert dest.read_text(encoding='utf-8')==body
        out=js(R/(dest.stem.upper()+'_ACTUAL_RETURN.json'))
    else:
        dest.write_text(body,encoding='utf-8',newline='\n')
        out=run([sys.executable,str(dest)])
        writej(R/(dest.stem.upper()+'_ACTUAL_RETURN.json'),out)
    assert out['returncode']==0,out
    checks.append({'source':source_name,'source_sha256':sha(source.read_bytes()),'destination':dest_name,'destination_sha256':sha(dest.read_bytes()),'purpose':'Same read-only check with a new archival output path; previous frozen receipt unchanged'})
assert js(R/'FINAL_ISOLATION_AUDIT.json')['old_rounds_all_unchanged']
assert js(R/'FINAL_STOP_EVIDENCE_002.json')['owned_local_stop_checks_pass']
checks.append({'source':'inspect_stop_state.py','destination':'verify_final_stop_002.py','destination_sha256':sha((R/'verify_final_stop_002.py').read_bytes()),'purpose':'Standalone repeat after the enclosing archival Python command ended; preserve the earlier broad-query result and do not kill any process.'})
writej(R/'FINAL_CHECK_ADAPTERS.json',{'at_utc':now(),'checks':checks})
status=ROUND/'delivery/FINAL_STATUS.md'
assert not status.exists()
status.write_text(f'''# R006 最终封存状态

研究提交：{research}。该固定提交的 188 个选定文件已从远端 raw 接口回读，全部字节一致；原始回读逐项凭据为 REMOTE_READBACK.json。

数学：R005 C 的准确旧审查范围保留；R006 七篇正文均已封存，新增部分仅为作者级计算。M、一般 N2、一般 X2、完整 CB2D 均未证明，没有新独立验收或整题验证。主控最终实质合流、非主导去留挑战和 native 最终交付未完成，详情见 ../results/TASK_COVERAGE.md。

执行：同一 Goal 当前 paused。本轮本机进程于 2026-10-17T10:07:39.552060Z 停止；Goal 实际暂停为 2026-10-18T10:21:18Z，较截止晚 87219 秒。该缺口未被补写成按时完成。最终本机检查没有登记进程残留，8193 端口关闭；服务端取消无独立回执。旧 R001—R005 的 5709 个文件及路径集最终核验未变。

本封存提交只增加已完成回读、暂停及最终只读检查凭据。它本身的固定提交与逐项远端回读由 runtime/CLOSURE_PUBLICATION.json 和 runtime/FINAL_CLOSURE_READBACK.json 在本机另记，避免声称一个提交包含其自身尚未发生的回读结果。原时窗不再恢复，不自动启动 R007。
''',encoding='utf-8',newline='\n')
names=[
 'delivery/REMOTE_READBACK.json','delivery/FINAL_STATUS.md',
 'runtime/RESEARCH_PUBLICATION_REQUEST.json','runtime/RESEARCH_STAGE_RETURN.json',
 'runtime/RESEARCH_COMMIT_RETURN.json','runtime/RESEARCH_PUBLICATION.json',
 'runtime/RESEARCH_PUSH_REQUEST.json','runtime/RESEARCH_PUSH_RESPONSE.json',
 'runtime/RESEARCH_READBACK_REQUEST.json','runtime/RESEARCH_READBACK_RESPONSE.json',
 'runtime/PUBLICATION_PATHS.txt','runtime/FINAL_GOAL_OBSERVATION.json','runtime/FINAL_ARCHIVE_CLOCK.json',
 'runtime/FINAL_ISOLATION_AUDIT.json','runtime/FINAL_STOP_EVIDENCE.json','runtime/FINAL_STOP_EVIDENCE_002.json',
 'runtime/verify_final_isolation.py','runtime/verify_final_stop.py',
 'runtime/VERIFY_FINAL_ISOLATION_ACTUAL_RETURN.json','runtime/VERIFY_FINAL_STOP_ACTUAL_RETURN.json',
 'runtime/FINAL_CHECK_ADAPTERS.json','runtime/prepare_final_closure.py',
 'runtime/prepare_final_closure_first_attempt.py','runtime/prepare_standalone_stop_check.py',
 'runtime/CLOSURE_FIRST_CHECK_NOTE.json','runtime/verify_final_stop_002.py','runtime/VERIFY_FINAL_STOP_002_ACTUAL_RETURN.json',
 'runtime/CLOSURE_PATHS.txt','runtime/CLOSURE_BUNDLE_MANIFEST.json']
paths=sorted(PREFIX+n for n in names)
(R/'CLOSURE_PATHS.txt').write_text('\n'.join(paths)+'\n',encoding='utf-8')
entries={}
for path in paths:
    if path.endswith('/CLOSURE_BUNDLE_MANIFEST.json'):continue
    b=(REPO/path).read_bytes();entries[path]={'bytes':len(b),'sha256':sha(b),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
writej(R/'CLOSURE_BUNDLE_MANIFEST.json',{'at_utc':now(),'kind':'ARCHIVAL_RECEIPTS_ONLY','research_commit':research,'research_raw_readback_all_equal':True,'research_requirements_complete':False,'Goal_current_status':'paused','Goal_paused_on_time':False,'files':entries})
secrets=re.compile(rb'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|sk-[A-Za-z0-9_-]{30,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|encrypted_content"\s*:\s*"|protected_payload"\s*:\s*"')
assert not [p for p in paths if secrets.search((REPO/p).read_bytes())]
add=['git','add','--pathspec-from-file='+str(R/'CLOSURE_PATHS.txt')]
commit=['git','-c','user.name=ddd99-debug','-c','user.email=291098338+ddd99-debug@users.noreply.github.com','commit','--quiet','-m','CB2D R006: seal fixed readback and late Goal pause evidence']
writej(R/'CLOSURE_PUBLICATION_REQUEST.json',{'saved_before_mutation_at_utc':now(),'branch':BRANCH,'parent':research,'argv':[add,commit],'scope':'New R006 archival receipts only; no model work, force push, merge or PR.'})
ar=run(add);writej(R/'CLOSURE_STAGE_RETURN.json',ar);assert ar['returncode']==0
changes=git('diff','--cached','--name-status').decode().splitlines()
assert len(changes)==len(paths) and all(x.startswith('A\t'+PREFIX) for x in changes),changes
for path in paths:assert git('show',':'+path)==(REPO/path).read_bytes(),path
cr=run(commit);writej(R/'CLOSURE_COMMIT_RETURN.json',cr);assert cr['returncode']==0
head=git('rev-parse','HEAD').decode().strip()
writej(R/'CLOSURE_PUBLICATION.json',{'committed_at_utc':now(),'closure_commit':head,'research_commit':research,'branch':BRANCH,'selected_files':len(paths),'scope':'Archival receipts only; unfinished mathematical target unchanged','push_status':'PENDING_SEPARATE_RECEIPT'})
print(json.dumps({'closure_commit':head,'research_commit':research,'files':len(paths),'Goal':'paused','M':'UNPROVED'}))
