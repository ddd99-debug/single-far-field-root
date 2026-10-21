from audit_local import ROOT,GEN,OUT,record
from pathlib import Path
import shutil,subprocess,json,os,time
PY=r'C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
base=ROOT/'v158a/generation';assert not base.exists()
old=json.loads((OUT/'audit_replay.json').read_text())
failed=[r for r in old if not r['complete_json_equal']]
omit={r['output'] for r in failed}|{'results/c158/COVERAGE_LEDGER.json'}
shutil.copytree(GEN,base,ignore=lambda folder,names:[n for n in names if (Path(folder)/n).relative_to(GEN).as_posix() in omit])
env=os.environ.copy()
for name in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS']:env[name]='2'
results=[]
for i,r in enumerate(failed):
    script=r['script'];args=['068'] if script.endswith('coverage_union_029.py') else []
    assert not (base/r['output']).exists()
    cmd=[PY,script,*args];t=time.time()
    p=subprocess.run(cmd,cwd=str(base)[4:],env=env,capture_output=True,text=True,encoding='utf-8',errors='replace')
    log=OUT/f'audit_retry_{i:02d}.log';log.write_text(p.stdout+'\nSTDERR\n'+p.stderr,encoding='utf-8')
    same=p.returncode==0 and json.loads((base/r['output']).read_text())==json.loads((GEN/r['output']).read_text())
    rec={'script':script,'output':r['output'],'exit_code':p.returncode,'complete_json_equal':same,'seconds':time.time()-t,'log':log.name}
    results.append(rec);record('events',rec);print(json.dumps(rec),flush=True)
    if not same:record('failed_checks',{'type':'replay_discrepancy_retry','details':rec})
(OUT/'audit_retry.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
print('COMPLETE',len(results),'ALL_MATCH',all(r['complete_json_equal'] for r in results),flush=True)
