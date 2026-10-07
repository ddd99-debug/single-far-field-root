from pathlib import Path
from datetime import datetime, timezone
import subprocess, hashlib, json, sys

sys.dont_write_bytecode=True
relay=Path(__file__).resolve().parent.parent
native=relay/'.runtime/generation'
pid='relay001/continuation_016_complex_order'
work=relay/'.runtime/root_exact_complex_order_reproduction_001'
public=relay/'continuation_016/root_exact_complex_order_reproduction'
assert not work.exists() and not public.exists()
generation=work/'generation'
srcdir=generation/'results'/pid
logdir=generation/'logs'/pid
srcdir.mkdir(parents=True)
logdir.mkdir(parents=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
enc=lambda x:(json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode()
bindings=[]
for name in ['certify_blocks.py','radial_interval_tests.py']:
    original=native/'results'/pid/name
    dest=srcdir/name
    dest.write_bytes(original.read_bytes())
    assert dest.read_bytes()==original.read_bytes()
    bindings.append({'original':str(original),'staged':str(dest),
                     'bytes':dest.stat().st_size,'sha256':sha(dest)})
commands=[['certify_blocks.py','02'],['radial_interval_tests.py']]
started=datetime.now(timezone.utc).isoformat()
runs=[]
for i,args in enumerate(commands,1):
    cmd=[sys.executable,'-X','utf8','-B',str(srcdir/args[0]),*args[1:]]
    t0=datetime.now(timezone.utc).isoformat()
    r=subprocess.run(cmd,cwd=generation,capture_output=True)
    t1=datetime.now(timezone.utc).isoformat()
    (work/f'run_{i}.stdout.txt').write_bytes(r.stdout)
    (work/f'run_{i}.stderr.txt').write_bytes(r.stderr)
    runs.append({'command':cmd,'cwd':str(generation),'started_utc':t0,
                 'finished_utc':t1,'exit_code':r.returncode,
                 'stdout_sha256':hashlib.sha256(r.stdout).hexdigest(),
                 'stderr_sha256':hashlib.sha256(r.stderr).hexdigest()})
    if r.returncode:
        (work/'FAILURE.json').write_bytes(enc({'runs':runs}))
        sys.exit(r.returncode)
comparisons=[]
for name in ['block_02_certificate.json','radial_interval_tests.json']:
    orig=native/'logs'/pid/name
    got=logdir/name
    comparisons.append({'name':name,'original_path':str(orig),'root_path':str(got),
                        'original_sha256':sha(orig),'root_sha256':sha(got),
                        'whole_bytes_equal':orig.read_bytes()==got.read_bytes()})
assert all(x['whole_bytes_equal'] for x in comparisons)
assert all(not (work/f'run_{i}.stderr.txt').read_bytes() for i in [1,2])
receipt={'status':'ROOT_UNCHANGED_CODE_EXACT_REPRODUCTION',
         'started_utc':started,'finished_utc':datetime.now(timezone.utc).isoformat(),
         'bindings':bindings,'runs':runs,'comparisons':comparisons,
         'scope':'Both complete raw outputs byte-identical to actual native originals. The exact finite M02 inverse and five radial samples/two residues are reproduced. Uniform infinite mathematics is a separate complete proof, not certified by samples. No absent-mpmath diagnostic was rerun, no installation or model/Lean/Git call occurred.',
         'original_target_completed':False,'fresh_verifier_verdict':None}
(work/'RECEIPT.json').write_bytes(enc(receipt))
public.mkdir()
for p in [*srcdir.iterdir(),*logdir.iterdir(),work/'RECEIPT.json',
          work/'run_1.stdout.txt',work/'run_1.stderr.txt',
          work/'run_2.stdout.txt',work/'run_2.stderr.txt']:
    raw=p.read_bytes()
    raw.decode('utf-8')
    assert len(raw)<1000000 and b'\0' not in raw
    (public/p.name).write_bytes(raw)
    assert (public/p.name).read_bytes()==raw
(public/'REPRODUCE_SOURCE.py').write_bytes(Path(__file__).read_bytes())
manifest={'scope':receipt['scope'],
          'files':[{'path':p.name,'bytes':p.stat().st_size,'sha256':sha(p)}
                   for p in sorted(public.iterdir())]}
(public/'MANIFEST.json').write_bytes(enc(manifest))
(public/'CHECKSUMS.sha256').write_text(''.join(sha(p)+'  '+p.name+'\n'
                                        for p in sorted(public.iterdir())),encoding='utf-8')
print(json.dumps({'receipt':str(public/'RECEIPT.json'),
                  'receipt_sha256':sha(public/'RECEIPT.json'),
                  'manifest_sha256':sha(public/'MANIFEST.json'),
                  'checksums_sha256':sha(public/'CHECKSUMS.sha256'),
                  'whole_comparisons':len(comparisons),'all_equal':True}))
