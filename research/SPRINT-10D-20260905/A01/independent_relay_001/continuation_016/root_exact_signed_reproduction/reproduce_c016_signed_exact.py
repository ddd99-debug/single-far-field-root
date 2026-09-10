from pathlib import Path
import hashlib, json, subprocess, sys, time
from datetime import datetime, timezone

relay = Path(__file__).resolve().parent.parent
src = relay / '.runtime/generation/results/relay001/continuation_016_signed_transform'
logs = relay / '.runtime/generation/logs/relay001/continuation_016_signed_transform'
private = relay / '.runtime/c016_root_exact_signed_reproduction'
public = relay / 'continuation_016/root_exact_signed_reproduction'
assert not private.exists() and not public.exists()
isolated = private / 'isolated'
dst = isolated / 'results/relay001/continuation_016_signed_transform'
outputs = isolated / 'logs/relay001/continuation_016_signed_transform'
dst.mkdir(parents=True)
outputs.mkdir(parents=True)
public.mkdir()
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
stamp = lambda: datetime.now(timezone.utc).isoformat()
names = ['certify_blocks.py', 'quadratic_base.py', 'transform_checks.py',
         'radial_head_check.py', 'reduction_checks.py']
sources = []
for name in names:
    p = dst/name
    p.write_bytes((src/name).read_bytes())
    assert sha(p) == sha(src/name)
    sources.append({'name':name,'source':str(src/name),'sha256':sha(p),'bytes':p.stat().st_size})
python = Path(r'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe')
receipt = {'status':'ROOT_COMPUTATIONAL_REPRODUCTION_ONLY', 'started_at_utc':stamp(),
           'root_authored':True, 'fresh_mathematical_verdict':False,
           'original_goal_completed':False, 'source_files':sources,
           'python':str(python), 'python_sha256':sha(python), 'runs':[]}
commands = [('certify_blocks.py',['02'],'block_02_certificate.json'),
            ('radial_head_check.py',[],'radial_head_check.json'),
            ('transform_checks.py',[],'transform_checks.json'),
            ('reduction_checks.py',[],'reduction_checks.json')]
for name, args, output in commands:
    start = stamp(); before=time.monotonic()
    command = [str(python),'-X','utf8','-B',str(dst/name),*args]
    proc = subprocess.run(command,cwd=isolated,capture_output=True)
    (private/(name+'.stdout')).write_bytes(proc.stdout)
    (private/(name+'.stderr')).write_bytes(proc.stderr)
    result = {'command':command,'started_at_utc':start,'finished_at_utc':stamp(),
              'elapsed_seconds':time.monotonic()-before,'exit_code':proc.returncode,
              'stdout_bytes':len(proc.stdout),'stderr_bytes':len(proc.stderr),
              'output_name':output}
    receipt['runs'].append(result)
    assert proc.returncode == 0, result
    produced=outputs/output; author=logs/output
    result.update(output_sha256=sha(produced),author_output_sha256=sha(author),
                  output_bytes=produced.stat().st_size,
                  whole_output_byte_identical=produced.read_bytes()==author.read_bytes())
    assert result['whole_output_byte_identical'], result
    json.loads(produced.read_text(encoding='utf-8'))
for name in names:
    assert (dst/name).read_bytes() == (src/name).read_bytes()
receipt['finished_at_utc']=stamp()
receipt['scope']='Unmodified native source bytes rerun under the same installed interpreter; four complete raw certificates compare byte-for-byte. Exact arithmetic computations do not replace the complete infinite proofs or fresh verification. Rounded diagnostics were not rerun.'
(private/'EXECUTION_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
copies=[]
for name in names: copies.append((dst/name,Path('source')/name))
for name,args,output in commands:
    copies += [(outputs/output,Path('results')/output),
               (private/(name+'.stdout'),Path('terminal')/(name+'.stdout')),
               (private/(name+'.stderr'),Path('terminal')/(name+'.stderr'))]
copies += [(private/'EXECUTION_RECEIPT.json',Path('EXECUTION_RECEIPT.json')),
           (Path(__file__),Path('reproduce_c016_signed_exact.py'))]
rows=[]
for original,relative in copies:
    target=public/relative;target.parent.mkdir(parents=True,exist_ok=True)
    target.write_bytes(original.read_bytes())
    assert sha(target)==sha(original)
    rows.append({'path':relative.as_posix(),'sha256':sha(target),'bytes':target.stat().st_size,
                 'source_path':str(original),'source_sha256':sha(original)})
(public/'SCOPE.md').write_text('# Root exact signed-transform reproduction\n\n'+receipt['scope']+'\n\nStatus: ROOT_COMPUTATIONAL_REPRODUCTION_ONLY. Original target UNRESOLVED. No Lean build or mathematical verifier was run here.\n',encoding='utf-8')
rows.append({'path':'SCOPE.md','sha256':sha(public/'SCOPE.md'),'bytes':(public/'SCOPE.md').stat().st_size})
(public/'MANIFEST.json').write_text(json.dumps({'scope':receipt['scope'],'files':rows},indent=2)+'\n',encoding='utf-8')
checksum_rows=[]
for p in sorted(public.rglob('*')):
    if p.is_file():
        p.read_text(encoding='utf-8')
        assert b'\x00' not in p.read_bytes() and p.stat().st_size<1000000
        checksum_rows.append(sha(p)+'  '+p.relative_to(public).as_posix())
(public/'CHECKSUMS.sha256').write_text('\n'.join(checksum_rows)+'\n',encoding='utf-8')
print(json.dumps({'receipt_sha256':sha(public/'EXECUTION_RECEIPT.json'),
                  'manifest_sha256':sha(public/'MANIFEST.json'),
                  'checksums_sha256':sha(public/'CHECKSUMS.sha256'),
                  'files':len(list(public.rglob('*'))),'all_four_outputs_whole_byte_equal':True,
                  'runs':receipt['runs']},indent=2))
