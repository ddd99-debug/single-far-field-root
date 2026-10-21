"""Run inspected read-only certificate reconstruction in a fresh owned copy."""
from audit_local import ROOT,GEN,OUT,record
import sys,shutil,subprocess,json,hashlib,time
scratch=OUT/'scratch/generation'
assert not scratch.exists(), 'never overwrite an earlier replay'
shutil.copytree(GEN,scratch)
record('events',{'event':'scratch_copy_created','source':str(GEN),'copy':str(scratch),'bytes_preserved':True})
results=[]
for c in range(11,17):
    cmd=[sys.executable,'results/c158/scripts/recheck_band_037.py',str(c)]
    t=time.time()
    p=subprocess.run(cmd,cwd=str(scratch)[4:],capture_output=True,text=True,encoding='utf-8',errors='replace')
    log=OUT/f'exact_recheck_{c}.log'
    log.write_text(p.stdout+'\nSTDERR\n'+p.stderr,encoding='utf-8')
    r={'family':c,'command':cmd,'cwd':str(scratch),'exit_code':p.returncode,'seconds':time.time()-t,'log':str(log),'scope':'all saved certificate data and indices; no floating node recomputation'}
    results.append(r);record('events',r)
    print(json.dumps(r),flush=True)
(OUT/'exact_replay.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
