from pathlib import Path
from datetime import datetime, timezone
import subprocess, hashlib, json, sys

sys.dont_write_bytecode=True
relay=Path(__file__).resolve().parent.parent
native=relay/'.runtime/generation'
pid='relay001/continuation_016_mixed_lower'
work=relay/'.runtime/root_exact_mixed_lower_reproduction_001'
public=relay/'continuation_016/root_exact_mixed_lower_reproduction'
assert not work.exists() and not public.exists()
generation=work/'generation'
srcdir=generation/'results'/pid
logdir=generation/'logs'/pid
srcdir.mkdir(parents=True)
logdir.mkdir(parents=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
enc=lambda x:(json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode()
bindings=[]
names=['certify_blocks.py','quadratic_base.py','transform_checks.py',
       'reduction_checks.py','new_exact_tests_v2.py']
for name in names:
    original=native/'results'/pid/name
    dest=srcdir/name
    dest.write_bytes(original.read_bytes())
    assert dest.read_bytes()==original.read_bytes()
    bindings.append({'original':str(original),'staged':str(dest),
                     'bytes':dest.stat().st_size,'sha256':sha(dest)})
commands=[['certify_blocks.py','02'],['transform_checks.py'],
          ['reduction_checks.py'],['new_exact_tests_v2.py']]
started=datetime.now(timezone.utc).isoformat()
runs=[]
for i,args in enumerate(commands,1):
    cmd=[sys.executable,'-X','utf8','-B',str(srcdir/args[0]),*args[1:]]
    t0=datetime.now(timezone.utc).isoformat()
    result=subprocess.run(cmd,cwd=generation,capture_output=True)
    t1=datetime.now(timezone.utc).isoformat()
    (work/f'run_{i}.stdout.txt').write_bytes(result.stdout)
    (work/f'run_{i}.stderr.txt').write_bytes(result.stderr)
    runs.append({'command':cmd,'cwd':str(generation),'started_utc':t0,
                 'finished_utc':t1,'exit_code':result.returncode,
                 'stdout_sha256':hashlib.sha256(result.stdout).hexdigest(),
                 'stderr_sha256':hashlib.sha256(result.stderr).hexdigest()})
    if result.returncode:
        (work/'FAILURE.json').write_bytes(enc({'runs':runs}))
        sys.exit(result.returncode)
comparisons=[]
for name in ['block_02_certificate.json','transform_checks.json',
             'reduction_checks.json','new_exact_tests.json']:
    original=native/'logs'/pid/name
    got=logdir/name
    row={'name':name,'original_path':str(original),'root_path':str(got),
         'original_sha256':sha(original),'root_sha256':sha(got),
         'whole_bytes_equal':original.read_bytes()==got.read_bytes()}
    if name=='new_exact_tests.json':
        old=json.loads(original.read_bytes());new=json.loads(got.read_bytes())
        row['timestamp_utc_original']=old.pop('timestamp_utc')
        row['timestamp_utc_root']=new.pop('timestamp_utc')
        assert old==new
        row['complete_values_equal_except_exact_key']='timestamp_utc'
        row['mathematical_or_source_hash_fields_ignored']=[]
    else:
        assert row['whole_bytes_equal']
    comparisons.append(row)
for binding in bindings:
    assert sha(Path(binding['original']))==binding['sha256']
    assert sha(Path(binding['staged']))==binding['sha256']
assert all(not (work/f'run_{i}.stderr.txt').read_bytes() for i in range(1,5))
scope=('Four real runs of five byte-identical unchanged sources. Three whole raw '
       'reports are byte-identical; new_exact_tests has all complete JSON values '
       'equal except its one actual execution timestamp_utc. No mathematical '
       'value, source hash, runtime version, interval or algebra case is ignored. '
       'These reproduce finite exact arithmetic, not the all-index proofs, '
       'actual signed lower, QTAIL or physical endpoint. The failed native test '
       'predecessor is preserved separately and is not represented as successful.')
receipt={'status':'ROOT_UNCHANGED_CODE_EXACT_REPRODUCTION',
         'started_utc':started,'finished_utc':datetime.now(timezone.utc).isoformat(),
         'bindings':bindings,'runs':runs,'comparisons':comparisons,'scope':scope,
         'original_target_completed':False,'fresh_verifier_verdict':None}
(work/'RECEIPT.json').write_bytes(enc(receipt))
public.mkdir()
paths=[*srcdir.iterdir(),*logdir.iterdir(),work/'RECEIPT.json']
for i in range(1,5):
    paths.extend([work/f'run_{i}.stdout.txt',work/f'run_{i}.stderr.txt'])
for source in paths:
    raw=source.read_bytes();raw.decode('utf-8')
    assert len(raw)<1000000 and b'\0' not in raw
    with (public/source.name).open('xb') as stream:stream.write(raw)
    assert (public/source.name).read_bytes()==raw
(public/'REPRODUCE_SOURCE.py').write_bytes(Path(__file__).read_bytes())
(public/'README.md').write_text('# Root exact mixed-lower reproduction\n\n'+scope+
    '\n\nThe copied orchestration script is an archival record. For portable '
    'reproduction, create a new tree generation/results/relay001/'
    'continuation_016_mixed_lower and the matching generation/logs/relay001/'
    'continuation_016_mixed_lower directory. Put the five unchanged mathematical '
    'sources in the results directory. Use the existing Python with -X utf8 -B, '
    'cwd generation, to run certify_blocks.py 02, transform_checks.py, '
    'reduction_checks.py, and new_exact_tests_v2.py in that order. Never rerun '
    'onto frozen native or publication outputs. Inspect every actual exit and '
    'compare full reports with the exact timestamp exception documented in '
    'RECEIPT.json. No installation is needed.\n',encoding='utf-8',newline='\n')
manifest={'scope':scope,'files':[{'path':p.name,'bytes':p.stat().st_size,
            'sha256':sha(p)} for p in sorted(public.iterdir())]}
(public/'MANIFEST.json').write_bytes(enc(manifest))
(public/'CHECKSUMS.sha256').write_text(''.join(sha(p)+'  '+p.name+'\n'
                    for p in sorted(public.iterdir())),encoding='utf-8',newline='\n')
print(json.dumps({'receipt':str(public/'RECEIPT.json'),
                  'receipt_sha256':sha(public/'RECEIPT.json'),
                  'manifest_sha256':sha(public/'MANIFEST.json'),
                  'checksums_sha256':sha(public/'CHECKSUMS.sha256'),
                  'runs':len(runs),'whole_raw_equal':3,
                  'complete_json_equal_except_timestamp':1}))
