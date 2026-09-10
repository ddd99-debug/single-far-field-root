from pathlib import Path
import shutil, subprocess, sys, json, hashlib, datetime
root=Path(__file__).resolve().parent
decoded=root/'decoded'
dest=root/'reproduction'
dest.mkdir(exist_ok=False)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
lane='continuation_016_complex_order'
code=dest/'generation/results/relay001'/lane
logs=dest/'generation/logs/relay001'/lane
code.mkdir(parents=True); logs.mkdir(parents=True)
bindings=[]
for name in ['certify_blocks.py','radial_interval_tests.py']:
    src=decoded/'generation/results/relay001'/lane/name
    out=code/name
    shutil.copyfile(src,out)
    assert sha(src)==sha(out)
    bindings.append({'name':name,'sha256':sha(out),'exact_copy':True})
runs=[]
for script,args in [('certify_blocks.py',[m]) for m in ['02','13','24','35']]+[('radial_interval_tests.py',[])]:
    command=[sys.executable,'-X','utf8','-B',str(code/script)]+args
    p=subprocess.run(command,cwd=dest/'generation',capture_output=True)
    stem=script.replace('.py','')+('_'+args[0] if args else '')
    (dest/(stem+'.stdout.log')).write_bytes(p.stdout)
    (dest/(stem+'.stderr.log')).write_bytes(p.stderr)
    runs.append({'command':command,'exit_code':p.returncode,'stdout_sha256':hashlib.sha256(p.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(p.stderr).hexdigest()})
    assert p.returncode==0, p.stderr.decode()
comparisons=[]
for name in ['block_02_certificate.json','radial_interval_tests.json']:
    original=decoded/'generation/logs/relay001'/lane/name
    new=logs/name
    comparisons.append({'name':name,'original_sha256':sha(original),'reproduced_sha256':sha(new),'bytes_equal':original.read_bytes()==new.read_bytes(),'parsed_equal':json.loads(original.read_bytes())==json.loads(new.read_bytes())})
receipt={'bindings':bindings,'runs':runs,'comparisons':comparisons,'scope':'Exact finite arithmetic and theorem-dependent sample reproduction; no uniform theorem inferred from samples.'}
(dest/'REPRODUCTION_RECEIPT.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
print(json.dumps({'runs':[r['exit_code'] for r in runs],'comparisons':comparisons},indent=2))
