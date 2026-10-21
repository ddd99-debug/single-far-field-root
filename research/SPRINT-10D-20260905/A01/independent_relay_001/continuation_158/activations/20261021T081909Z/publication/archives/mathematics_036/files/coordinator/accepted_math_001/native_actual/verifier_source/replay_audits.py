"""Replay inspected exact audits with fresh destinations, preserving all input trees."""
from audit_local import GEN,OUT,record
from pathlib import Path
import os,shutil,subprocess,json,time
PY=r'C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
base=OUT/'audit_replay/generation'
assert not base.exists()
jobs=[]
C='results/c158/certificate_013/'
S='results/c158/scripts/'
for c in range(11,17):
    jobs += [(S+f'analytic_013_{c}.py',[],C+f'ANALYTIC_{c}.json'),(C+f'audit_{c}.py',[],C+f'IEEE_{c}.json'),(C+f'point_audit_{c}.py',[],C+f'POINT_IEEE_{c}.json')]
jobs += [(S+'node_input_audit_021.py',[],C+'NODE_INPUT_AUDIT_021.json'),(S+'primitive_checks_036.py',[],C+'PRIMITIVE_CHECKS_036.json'),(S+'graph_consistency_048.py',[],C+'GRAPH_CONSISTENCY_048.json'),(S+'direct_cover_059.py',[],C+'DIRECT_COVER_059.json')]
for label in ['reduction','transfer']:
    jobs += [(f'results/c158/checks_001/check_c158_{label}.py',[],f'results/c158/checks_001/C158_{label.upper()}_CHECK.json')]
jobs += [(S+'coverage_union_029.py',['068'],'results/c158/COVERAGE_LEDGER_068.json')]
omit={o for s,a,o in jobs}|{'results/c158/COVERAGE_LEDGER.json'}
def ignore(folder,names):
    return [n for n in names if (Path(folder)/n).relative_to(GEN).as_posix() in omit]
shutil.copytree(GEN,base,ignore=ignore)
env=os.environ.copy()
for name in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS']: env[name]='2'
records=[]
for index,(script,args,output) in enumerate(jobs):
    assert not (base/output).exists()
    t=time.time()
    cmd=[PY,script,*args]
    p=subprocess.run(cmd,cwd=str(base)[4:],env=env,capture_output=True,text=True,encoding='utf-8',errors='replace')
    log=OUT/f'audit_replay_{index:02d}.log';log.write_text(p.stdout+'\nSTDERR\n'+p.stderr,encoding='utf-8')
    same=False
    if p.returncode==0:
        same=json.loads((base/output).read_text(encoding='utf-8'))==json.loads((GEN/output).read_text(encoding='utf-8'))
    r={'script':script,'output':output,'exit_code':p.returncode,'complete_json_equal':same,'seconds':time.time()-t,'log':log.name}
    records.append(r);record('events',r);print(json.dumps(r),flush=True)
    if p.returncode or not same: record('failed_checks',{'type':'replay_discrepancy','details':r})
(OUT/'audit_replay.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
print('COMPLETE',len(records),'ALL_MATCH',all(r['complete_json_equal'] for r in records),flush=True)
