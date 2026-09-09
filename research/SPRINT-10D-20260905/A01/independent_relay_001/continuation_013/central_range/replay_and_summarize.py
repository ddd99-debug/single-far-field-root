"""Fresh local exact arithmetic replay and lossless-for-the-bound compression."""
from pathlib import Path
import subprocess,sys,json,hashlib,datetime
from flint import arb,ctx
ctx.prec=256
root=Path.cwd().resolve(); out=Path(__file__).resolve().parent
logs=root/'logs/relay001/continuation_013_central_range'; logs.mkdir(parents=True,exist_ok=True)
dest=out/'REPLAY_REPORT.json'
if dest.exists(): raise FileExistsError(dest)
runs=[]
for stem,argv in [
 ('family',[out/'certify_homogeneous_family.py','--output','HOMOGENEOUS_FAMILY_REPLAY.json']),
 ('algebra_audit',[out/'check_algebra_and_audit.py','--output','ALGEBRA_AND_AUDIT_REPLAY.json']),
 ('first_order_roots',[root/'data/relay001/continuation_013_central_range.refs/c006/certify_complex_dipole.py','--output',out/'FIRST_ORDER_REPLAY.json'])]:
    command=[sys.executable,'-B']+[str(v) for v in argv]
    started=datetime.datetime.now(datetime.timezone.utc).isoformat()
    cp=subprocess.run(command,capture_output=True,cwd=root)
    for suffix,content in [('stdout',cp.stdout),('stderr',cp.stderr)]:
        target=logs/(stem+'.'+suffix+'.txt')
        if target.exists(): raise FileExistsError(target)
        target.write_bytes(content)
    runs.append({'command':command,'started_utc':started,'exit_code':cp.returncode,'log_stem':stem})
    assert cp.returncode==0
def read(p): return json.loads(p.read_text(encoding='utf-8'))
a=read(out/'HOMOGENEOUS_FAMILY.json'); b=read(out/'HOMOGENEOUS_FAMILY_REPLAY.json')
a.pop('elapsed_seconds'); b.pop('elapsed_seconds'); assert a==b
assert read(out/'ALGEBRA_AND_AUDIT.json')==read(out/'ALGEBRA_AND_AUDIT_REPLAY.json')
oldcert=root/'data/relay001/continuation_013_central_range.refs/c006/complex_dipole_certificate.json'
assert read(out/'FIRST_ORDER_REPLAY.json')==read(oldcert)
summary=[]; count=0
for rec in b['records']:
    blocks=[]
    for block in rec['blocks']:
        uppers=[next(n for n in range(1,1001) if arb(row)<n) for row in block['all_inverse_row_sum_bounds']]
        count+=len(uppers)
        blocks.append({'first':block['first'],'last':block['last'],'strict_integer_upper_bounds':uppers})
    summary.append({'p':rec['p'],'blocks':blocks})
assert count==8253
compact={'description':'Each integer is a strict upper bound for one FULL retained inverse-row ball; no inverse row omitted.',
         'full_certificate_sha256':hashlib.sha256((out/'HOMOGENEOUS_FAMILY_REPLAY.json').read_bytes()).hexdigest(),
         'inverse_rows':count,'blocks':252,'finite_p_range':[0,125],
         'uniform_strict_upper_bound':1000,'records':summary,'passed':True}
(out/'COMPACT_INVERSE_CERTIFICATE.json').write_text(json.dumps(compact,separators=(',',':'))+'\n')
result={'runs':runs,'all_math_fields_equal':True,'all_inverse_rows_read_and_bounded':count,
        'first_order_replay_full_json_equal':True,'native_verifier_invoked':False,'passed':True}
dest.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'runs':len(runs),'all_exit_zero':True,'all_math_fields_equal':True,'all_inverse_rows':count,
                  'compact_bytes':(out/'COMPACT_INVERSE_CERTIFICATE.json').stat().st_size,'native_verifier_invoked':False},indent=2))
