from pathlib import Path
import shutil, subprocess, sys, json, hashlib
root=Path(__file__).resolve().parent
decoded=root/'decoded'
dest=root/'reproduction'
lane='continuation_016_signed_transform'
code=dest/'generation/results/relay001'/lane
logs=dest/'generation/logs/relay001'/lane
code.mkdir(parents=True);logs.mkdir(parents=True)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
bindings=[]
for name in ['certify_blocks.py','quadratic_base.py','radial_head_check.py','transform_checks.py','reduction_checks.py']:
    src=decoded/'generation/results/relay001'/lane/name
    out=code/name
    shutil.copyfile(src,out)
    assert sha(src)==sha(out)
    bindings.append({'name':name,'sha256':sha(out),'exact_copy':True})
runs=[]
comparisons=[]
for stem in ['radial_head_check','transform_checks','reduction_checks']:
    command=[sys.executable,'-X','utf8','-B',str(code/(stem+'.py'))]
    p=subprocess.run(command,cwd=dest/'generation',capture_output=True)
    (dest/(stem+'.stdout.log')).write_bytes(p.stdout)
    (dest/(stem+'.stderr.log')).write_bytes(p.stderr)
    runs.append({'command':command,'exit_code':p.returncode})
    assert p.returncode==0,p.stderr.decode()
    original=decoded/'generation/logs/relay001'/lane/(stem+'.json')
    new=logs/(stem+'.json')
    comparisons.append({'name':stem,'original_sha256':sha(original),'reproduced_sha256':sha(new),'bytes_equal':original.read_bytes()==new.read_bytes()})
(dest/'ALGEBRA_REPRODUCTION_RECEIPT.json').write_text(json.dumps({'bindings':bindings,'runs':runs,'comparisons':comparisons},indent=2),encoding='utf-8')
print(json.dumps(comparisons,indent=2))
